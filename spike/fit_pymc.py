import time
from importlib.metadata import version

from make_data import SEED, make_data, run

SETTINGS = {"nuts_sampler": "nutpie", "target_accept": 0.9}


def fit(n_channels, n_weeks):
    import arviz as az
    from pymc_marketing.mmm import GeometricAdstock, LogisticSaturation
    from pymc_marketing.mmm.mmm import MMM

    frame, channels = make_data(n_channels, n_weeks)
    X = frame.drop(columns=["revenue"])
    y = frame["revenue"]
    mmm = MMM(
        date_column="date",
        channel_columns=channels,
        control_columns=["demand"],
        target_column="revenue",
        adstock=GeometricAdstock(l_max=8),
        saturation=LogisticSaturation(),
    )
    mmm.build_model(X, y)
    start = time.monotonic()
    idata = mmm.fit(X=X, y=y, random_seed=SEED, progressbar=False, **SETTINGS)
    sample_s = time.monotonic() - start
    names = [variable.name for variable in mmm.model.free_RVs]
    rhat = az.rhat(idata["posterior"].to_dataset()[names])
    posterior = idata["posterior"]
    return {
        "library": "pymc-marketing",
        "sample_s": round(sample_s, 1),
        "max_rhat": round(max(float(rhat[name].max()) for name in names), 4),
        "divergences": int(idata["sample_stats"]["diverging"].sum()),
        "settings": dict(
            SETTINGS,
            chains=posterior.sizes["chain"],
            draws=posterior.sizes["draw"],
            sample_stats_attrs={k: str(v) for k, v in idata["sample_stats"].attrs.items() if "tun" in k or "sampl" in k},
        ),
        "versions": {name: version(name) for name in ["pymc-marketing", "pymc", "pytensor", "nutpie", "numpy"]},
    }


if __name__ == "__main__":
    run(__file__, fit)
