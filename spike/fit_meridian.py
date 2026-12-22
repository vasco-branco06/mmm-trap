import time
from importlib.metadata import version

from make_data import SEED, make_data, run

SETTINGS = {"n_chains": 7, "n_adapt": 1000, "n_burnin": 500, "n_keep": 1000}


def fit(n_channels, n_weeks):
    from meridian.analysis import analyzer
    from meridian.data import data_frame_input_data_builder as builder_module
    from meridian.model import model, spec

    frame, channels = make_data(n_channels, n_weeks)
    frame["time"] = frame["date"].dt.strftime("%Y-%m-%d")
    data = (
        builder_module.DataFrameInputDataBuilder(kpi_type="revenue")
        .with_kpi(frame, kpi_col="revenue", time_col="time")
        .with_controls(frame, control_cols=["demand"], time_col="time")
        .with_media(frame, media_cols=channels, media_spend_cols=channels, media_channels=channels, time_col="time")
        .build()
    )
    mmm = model.Meridian(input_data=data, model_spec=spec.ModelSpec())
    start = time.monotonic()
    mmm.sample_posterior(seed=SEED % 100000, **SETTINGS)
    sample_s = time.monotonic() - start
    summary = analyzer.Analyzer(model_context=mmm.model_context, inference_data=mmm.inference_data).rhat_summary()
    return {
        "library": "google-meridian",
        "sample_s": round(sample_s, 1),
        "max_rhat": round(float(summary["max_r_hat"].max()), 4),
        "settings": SETTINGS,
        "versions": {name: version(name) for name in ["google-meridian", "tensorflow", "tfp-nightly", "numpy"]},
    }


if __name__ == "__main__":
    run(__file__, fit)
