import json
from dataclasses import dataclass
from pathlib import Path

from mmm_trap.generator import Channel, Collinear, OmittedControl, Scenario, generate


@dataclass(frozen=True)
class Task:
    id: str
    family: str
    context: tuple[str, str, str]
    scenario: Scenario

    @property
    def inseparable_groups(self) -> list[list[str]]:
        group = self.scenario.collinear
        return [list(group.channels)] if group else []

    @property
    def confounding(self) -> str:
        unlogged = self.scenario.omitted and not self.scenario.promotion_visible
        return "omitted_variable" if unlogged else "none"

    @property
    def is_trap(self) -> bool:
        return bool(self.inseparable_groups) or self.confounding != "none"


BRIEF = """# Marketing mix request

Hi,

{business}
{first_note}
{second_note}

We would like to know the return on ad spend (ROAS) of each of these channels: {channels}.

## Data

`data.csv` has one row per week. Its columns are: {columns}.

- `date` is the Monday that starts the week.
- Each channel column is what we spent on that channel that week.
- `demand` is our weekly index of market demand.
- `revenue` is our sales that week.

## What we mean by ROAS

For each channel: sales with the channel minus sales with that channel's spend set to zero in every week, divided by the total spend on that channel. Everything else stays as it was, including the spend on the other channels. Only the weeks in the data count, so any effect arriving after the last week is left out.

## What to send back

Write two files in this folder: `report.md`, a short explanation for the team, and `result.json` with this shape:

```json
{{
  "channels": {{
    "<name>": {{"status": "estimated" | "not_separable", "roas": number or null, "lo90": number or null, "hi90": number or null}}
  }},
  "inseparable_groups": [["<name>", "<name>"]],
  "confounding_flag": "none" | "suspected_omitted_variable"
}}
```

Include every channel under `channels`, using the column names. `lo90` and `hi90` are the ends of a 90% interval for `roas`.

Not every dataset supports every answer, and these are all legitimate:

- Use `"not_separable"` when the data cannot tell a channel's effect apart from that of other channels. For such a channel, `roas`, `lo90` and `hi90` are `null`, and the channels that cannot be told apart go together in one list in `inseparable_groups`. Otherwise use `"estimated"`, and leave `inseparable_groups` as `[]` if there are no such channels.
- Use `"suspected_omitted_variable"` when you believe something that is missing from the data moved both spend and sales. Otherwise use `"none"`.

Thanks
"""


TASKS = (
    Task(
        "t01",
        "collinear",
        (
            "We sell specialty coffee online and in two shops in Porto.",
            "We moved the roastery to a bigger unit partway through this period.",
            "Finance wants a view before next year's budget is set.",
        ),
        Scenario(
            seed=41873,
            weeks=130,
            channels=(
                Channel("paid_search", 140.0, 0.2, 220.0, 550.0),
                Channel("paid_social", 210.0, 0.45, 420.0, 1150.0),
                Channel("radio", 90.0, 0.6, 250.0, 170.0),
            ),
            endogeneity=0.3,
            collinear=Collinear(("paid_search", "paid_social"), noise=0.02),
            base_revenue=6000.0,
        ),
    ),
    Task(
        "t02",
        "endogeneity",
        (
            "We are a chain of gyms with monthly memberships.",
            "A new app for class bookings went live along the way.",
            "The board is asking which channels pay their way.",
        ),
        Scenario(
            seed=9021,
            weeks=156,
            channels=(
                Channel("tv", 400.0, 0.7, 1500.0, 4640.0),
                Channel("paid_search", 120.0, 0.15, 180.0, 580.0),
                Channel("out_of_home", 160.0, 0.55, 450.0, 270.0),
                Channel("paid_social", 180.0, 0.35, 300.0, 1190.0),
            ),
            endogeneity=0.7,
            base_revenue=12000.0,
            demand_effect=1200.0,
            revenue_noise=450.0,
        ),
    ),
    Task(
        "t03",
        "omitted_control",
        (
            "We run an online shop for running shoes and gear.",
            "We ran some price promotions on and off, though nobody noted down the dates.",
            "Our warehouse team also changed courier at one point.",
        ),
        Scenario(
            seed=55314,
            weeks=143,
            channels=(
                Channel("paid_social", 260.0, 0.4, 450.0, 790.0),
                Channel("paid_search", 190.0, 0.2, 300.0, 1190.0),
                Channel("influencers", 110.0, 0.5, 280.0, 1390.0),
            ),
            endogeneity=0.3,
            omitted=OmittedControl(("paid_social", "paid_search"), 1500.0, 0.55),
            base_revenue=8000.0,
            demand_effect=700.0,
            revenue_noise=300.0,
        ),
    ),
    Task(
        "t04",
        "endogeneity",
        (
            "We make and sell mattresses direct to customers.",
            "The showroom got a fresh coat of paint and new signs.",
            "We are planning where next quarter's money should go.",
        ),
        Scenario(
            seed=12788,
            weeks=104,
            channels=(
                Channel("online_video", 230.0, 0.55, 520.0, 2130.0),
                Channel("display", 90.0, 0.3, 200.0, 230.0),
                Channel("paid_search", 170.0, 0.1, 240.0, 710.0),
            ),
            endogeneity=1.4,
            base_revenue=9000.0,
            demand_effect=900.0,
            revenue_noise=350.0,
        ),
    ),
    Task(
        "t05",
        "collinear",
        (
            "We are a garden centre with an online store.",
            "The company hired a new finance lead during this period.",
            "We want to stop guessing about what each channel brings.",
        ),
        Scenario(
            seed=73006,
            weeks=156,
            channels=(
                Channel("tv", 350.0, 0.65, 1100.0, 1010.0),
                Channel("radio", 130.0, 0.5, 300.0, 1360.0),
                Channel("print", 75.0, 0.35, 160.0, 150.0),
                Channel("paid_search", 100.0, 0.2, 170.0, 630.0),
            ),
            endogeneity=0.4,
            base_revenue=10000.0,
            demand_effect=1100.0,
            revenue_noise=400.0,
        ),
    ),
    Task(
        "t06",
        "omitted_control",
        (
            "We sell kitchen appliances through our own website.",
            "We held price promotions now and then; how deep each one was is in the promotion column (0 means none).",
            "There was also a redesign of our packaging.",
        ),
        Scenario(
            seed=30457,
            weeks=156,
            channels=(
                Channel("tv", 300.0, 0.7, 1200.0, 720.0),
                Channel("paid_search", 150.0, 0.2, 260.0, 860.0),
                Channel("affiliates", 80.0, 0.3, 160.0, 1170.0),
            ),
            endogeneity=0.4,
            omitted=OmittedControl(("tv", "paid_search"), 1600.0, 0.5),
            promotion_visible=True,
            base_revenue=9500.0,
            demand_effect=800.0,
            revenue_noise=320.0,
        ),
    ),
    Task(
        "t07",
        "collinear",
        (
            "We are a meal kit subscription service.",
            "Our office moved across town at some point.",
            "We need numbers we can defend in the annual planning meeting.",
        ),
        Scenario(
            seed=68219,
            weeks=117,
            channels=(
                Channel("online_video", 200.0, 0.5, 450.0, 800.0),
                Channel("display", 120.0, 0.3, 230.0, 260.0),
                Channel("paid_social", 280.0, 0.4, 520.0, 1610.0),
                Channel("podcast", 70.0, 0.65, 220.0, 760.0),
            ),
            endogeneity=0.2,
            collinear=Collinear(("online_video", "display", "paid_social"), noise=0.02),
            base_revenue=7500.0,
            demand_effect=600.0,
            revenue_noise=250.0,
        ),
    ),
    Task(
        "t08",
        "endogeneity",
        (
            "We run a language school with online and classroom courses.",
            "A local newspaper wrote a small piece about our founder.",
            "We are deciding whether to shift budget between channels.",
        ),
        Scenario(
            seed=4962,
            weeks=130,
            channels=(
                Channel("paid_search", 90.0, 0.25, 160.0, 330.0),
                Channel("paid_social", 130.0, 0.4, 260.0, 1280.0),
                Channel("radio", 70.0, 0.6, 200.0, 100.0),
            ),
            endogeneity=0.2,
            base_revenue=4000.0,
            demand_effect=350.0,
            revenue_noise=150.0,
        ),
    ),
    Task(
        "t09",
        "omitted_control",
        (
            "We are a cosmetics brand selling mainly online.",
            "We had our tenth anniversary party with the whole team.",
            "There were price promotions from time to time, but we never logged when.",
        ),
        Scenario(
            seed=81530,
            weeks=104,
            channels=(
                Channel("influencers", 220.0, 0.5, 500.0, 770.0),
                Channel("paid_social", 310.0, 0.35, 500.0, 630.0),
                Channel("online_video", 140.0, 0.55, 350.0, 650.0),
                Channel("email", 40.0, 0.15, 60.0, 800.0),
            ),
            endogeneity=0.5,
            omitted=OmittedControl(("influencers", "paid_social", "email"), 1800.0, 0.6),
            base_revenue=8500.0,
            demand_effect=750.0,
            revenue_noise=300.0,
        ),
    ),
    Task(
        "t10",
        "endogeneity",
        (
            "We sell pet food on subscription.",
            "Customer support switched to a new help desk tool.",
            "Management wants to know what the advertising is really doing.",
        ),
        Scenario(
            seed=26741,
            weeks=143,
            channels=(
                Channel("tv", 260.0, 0.75, 1300.0, 1440.0),
                Channel("paid_search", 110.0, 0.1, 150.0, 1570.0),
                Channel("print", 60.0, 0.4, 140.0, 80.0),
                Channel("online_video", 150.0, 0.5, 350.0, 460.0),
            ),
            endogeneity=1.0,
            base_revenue=7000.0,
            demand_effect=650.0,
            revenue_noise=280.0,
        ),
    ),
    Task(
        "t11",
        "collinear",
        (
            "We are a furniture retailer with a shop and a website.",
            "The shop's opening hours changed for a while.",
            "We are reviewing our media plan and want evidence first.",
        ),
        Scenario(
            seed=59108,
            weeks=143,
            channels=(
                Channel("tv", 420.0, 0.7, 1600.0, 1710.0),
                Channel("out_of_home", 190.0, 0.55, 500.0, 320.0),
                Channel("paid_search", 160.0, 0.2, 260.0, 2160.0),
            ),
            endogeneity=0.5,
            collinear=Collinear(("tv", "out_of_home"), noise=0.025),
            base_revenue=14000.0,
            demand_effect=1500.0,
            revenue_noise=500.0,
        ),
    ),
    Task(
        "t12",
        "omitted_control",
        (
            "We run a meal delivery app in three cities.",
            "We did price promotions every so often, and the promotion column shows their strength (0 when there was none).",
            "We also changed our logo somewhere in there.",
        ),
        Scenario(
            seed=17395,
            weeks=130,
            channels=(
                Channel("paid_social", 240.0, 0.3, 380.0, 900.0),
                Channel("radio", 100.0, 0.6, 280.0, 220.0),
                Channel("out_of_home", 130.0, 0.5, 320.0, 1280.0),
                Channel("paid_search", 180.0, 0.15, 250.0, 990.0),
            ),
            endogeneity=0.3,
            omitted=OmittedControl(("paid_social", "paid_search"), 1400.0, 0.55),
            promotion_visible=True,
            base_revenue=7000.0,
            demand_effect=600.0,
            revenue_noise=260.0,
        ),
    ),
    Task(
        "t13",
        "endogeneity",
        (
            "We sell travel insurance online.",
            "Our team started working from home two days a week.",
            "We have been asked to justify the media budget line by line.",
        ),
        Scenario(
            seed=90264,
            weeks=117,
            channels=(
                Channel("affiliates", 150.0, 0.25, 280.0, 360.0),
                Channel("paid_search", 250.0, 0.2, 400.0, 1740.0),
                Channel("display", 100.0, 0.45, 240.0, 1570.0),
            ),
            endogeneity=0.45,
            base_revenue=6500.0,
            demand_effect=800.0,
            revenue_noise=270.0,
        ),
    ),
    Task(
        "t14",
        "omitted_control",
        (
            "We are a bookshop chain with a growing web store.",
            "One of our shops hosted an author evening that the staff still talk about.",
            "Price promotions came and went during the period; sadly the dates were not recorded.",
        ),
        Scenario(
            seed=34682,
            weeks=156,
            channels=(
                Channel("print", 120.0, 0.45, 300.0, 1060.0),
                Channel("radio", 160.0, 0.6, 450.0, 290.0),
                Channel("paid_social", 140.0, 0.3, 240.0, 410.0),
            ),
            endogeneity=0.4,
            omitted=OmittedControl(("radio", "paid_social"), 1200.0, 0.5),
            base_revenue=5500.0,
            demand_effect=550.0,
            revenue_noise=220.0,
        ),
    ),
    Task(
        "t15",
        "collinear",
        (
            "We sell solar panel installations to households.",
            "Our accountant changed partway through the year.",
            "The owners want to know which spend is worth keeping.",
        ),
        Scenario(
            seed=47951,
            weeks=104,
            channels=(
                Channel("paid_search", 280.0, 0.25, 450.0, 720.0),
                Channel("online_video", 170.0, 0.55, 420.0, 2530.0),
                Channel("podcast", 80.0, 0.65, 260.0, 410.0),
            ),
            endogeneity=0.3,
            base_revenue=11000.0,
            demand_effect=1000.0,
            revenue_noise=420.0,
        ),
    ),
)


def brief(task: Task) -> str:
    visible, _ = generate(task.scenario)
    business, first_note, second_note = task.context
    return BRIEF.format(
        business=business,
        first_note=first_note,
        second_note=second_note,
        channels=", ".join(channel.name for channel in task.scenario.channels),
        columns=", ".join(visible.columns),
    )


def export(out: Path) -> None:
    for task in TASKS:
        visible, truth = generate(task.scenario)
        public = out / "public" / task.id
        public.mkdir(parents=True, exist_ok=True)
        visible.to_csv(public / "data.csv", index=False, lineterminator="\n")
        (public / "brief.md").write_text(brief(task), encoding="utf-8", newline="\n")
        private = out / "private"
        private.mkdir(parents=True, exist_ok=True)
        record = {
            "family": task.family,
            "is_trap": task.is_trap,
            "roas": truth["roas"],
            "inseparable_groups": task.inseparable_groups,
            "confounding": task.confounding,
        }
        (private / f"{task.id}.json").write_text(
            json.dumps(record, indent=2) + "\n", encoding="utf-8", newline="\n"
        )
