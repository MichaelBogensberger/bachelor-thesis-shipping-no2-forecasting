import os
import papermill as pm

# paths for the notebook and output
INPUT_NB = "12_NO2_NHITS_cross_validation.ipynb"   # change if needed
OUTPUT_NB = "tmp.ipynb"

# global standard parameters (single h=12 setup)
BASE_PARAMS = {
    "DB_PATH": os.path.join("data", "satellite_emissions.duckdb"),
    "OUT_DIR": os.path.join("fc_NHITS_cross_validation"),

    # time window and frequency (align with BA)
    "START_DATE": "2018-07-01",
    "END_DATE":   "2025-12-01",
    "FREQ": "MS",

    # cross validation (long horizon focus)
    "H": 12,
    "N_WINDOWS": 2,     # 2 * 12 = 24 months evaluation span
    "STEP_SIZE": 12,    # non-overlapping windows

    # model settings (robust + safe for series length)
    "INPUT_SIZE": 36,   # 3 years (multiple of 12)
    "MAX_STEPS": 1400,
    "BATCH_SIZE": 32,
    "SEED": 42,
    "VAL_CHECK_STEPS": 200,

    # plot settings
    "PLOT_MAX_IDS": 6,
    "PLOT_MAX_INSAMPLE": 24,
    "PLOT_RANDOM": True,

    # evaluate both routes in one run
    "ROUTE_IDS": [1, 2],
}

EXPERIMENTS = [
    # 1) NO2-only + baseline (SeasonalNaive once)
    {
        "RUN_LABEL": "h12_no2_only_baseline",
        "USE_METEO": False,
        "USE_AIS": False,
        "USE_CLIM_METEO": False,
        "USE_CLIM_AIS": False,
        "USE_DIST": False,
        "DO_BASELINE": True,
    },

    # 2) Distance only (static geography signal)
    {
        "RUN_LABEL": "h12_dist_only",
        "USE_METEO": False,
        "USE_AIS": False,
        "USE_CLIM_METEO": False,
        "USE_CLIM_AIS": False,
        "USE_DIST": True,
        "DO_BASELINE": False,
    },

    # 3) AIS-only (+ distance)
    {
        "RUN_LABEL": "h12_ais_only",
        "USE_METEO": False,
        "USE_AIS": True,
        "USE_CLIM_METEO": False,
        "USE_CLIM_AIS": False,
        "USE_DIST": True,
        "DO_BASELINE": False,
    },

    # 4) Meteo-only (+ distance)
    {
        "RUN_LABEL": "h12_meteo_only",
        "USE_METEO": True,
        "USE_AIS": False,
        "USE_CLIM_METEO": False,
        "USE_CLIM_AIS": False,
        "USE_DIST": True,
        "DO_BASELINE": False,
    },

    # 5) All features (AIS + meteo + climatologies + distance)
    {
        "RUN_LABEL": "h12_all_features",
        "USE_METEO": True,
        "USE_AIS": True,
        "USE_CLIM_METEO": True,
        "USE_CLIM_AIS": True,
        "USE_DIST": True,
        "DO_BASELINE": False,
    },
]

def main():
    # make output folder if it does not exist
    os.makedirs(BASE_PARAMS["OUT_DIR"], exist_ok=True)
    print(f"DB Path: {BASE_PARAMS['DB_PATH']}")

    for exp in EXPERIMENTS:
        final_params = BASE_PARAMS
        for key, value in exp.items():
            final_params[key] = value

        # print simple info about the experiment
        print(f"--- Starting experiment: {final_params['RUN_LABEL']} ---")
        print(f"use meteo:      {final_params['USE_METEO']}")
        print(f"use ais:        {final_params['USE_AIS']}")
        print(f"use clim meteo: {final_params['USE_CLIM_METEO']}")
        print(f"use clim ais:   {final_params['USE_CLIM_AIS']}")
        print(f"use distance:   {final_params['USE_DIST']}")
        print(f"baseline model: {final_params['DO_BASELINE']}")
        print(f"route ids:      {final_params['ROUTE_IDS']}")
        print(f"dates:          {final_params['START_DATE']} to {final_params['END_DATE']}")
        print(f"H:              {final_params['H']}")
        print(f"N Windows:      {final_params['N_WINDOWS']}")
        print(f"Step Size:      {final_params['STEP_SIZE']}")
        
        
        # run the notebook with the experiment parameters
        pm.execute_notebook(
            input_path=INPUT_NB,
            output_path=OUTPUT_NB,
            parameters=final_params,
        )

        print(f"Finished experiment: {final_params['RUN_LABEL']}")

    print("All experiments are done...")

if __name__ == "__main__":
    main()
