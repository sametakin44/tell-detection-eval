"""
Feature Registry — map of all feature sources for each region

From Wave 4.2 onwards all training/inference notebooks import
this module. To get the full feature set of a region:

    from feature_registry import get_region_config
    cfg = get_region_config('khabur')
    print(cfg['n_features_total'])  # 342
    print(cfg['composite_files'])    # ['khabur_2015_01.tif', ...]
"""

import os

FEATURE_REGISTRY = {
  "khabur": {
    "composite_files": [
      "khabur_2015_01.tif",
      "khabur_2015_02.tif",
      "khabur_2015_03.tif",
      "khabur_2015_04.tif",
      "khabur_2015_05.tif",
      "khabur_2015_06.tif",
      "khabur_2015_07.tif",
      "khabur_2015_08.tif",
      "khabur_2015_09.tif",
      "khabur_2015_10.tif",
      "khabur_2015_11.tif",
      "khabur_2015_12.tif",
      "khabur_2020_01.tif",
      "khabur_2020_02.tif",
      "khabur_2020_03.tif",
      "khabur_2020_04.tif",
      "khabur_2020_05.tif",
      "khabur_2020_06.tif",
      "khabur_2020_07.tif",
      "khabur_2020_08.tif",
      "khabur_2020_09.tif",
      "khabur_2020_10.tif",
      "khabur_2020_11.tif",
      "khabur_2020_12.tif"
    ],
    "dem_file": "khabur_dem.tif",
    "n_slots": 24,
    "slots": [
      [
        2015,
        1
      ],
      [
        2015,
        2
      ],
      [
        2015,
        3
      ],
      [
        2015,
        4
      ],
      [
        2015,
        5
      ],
      [
        2015,
        6
      ],
      [
        2015,
        7
      ],
      [
        2015,
        8
      ],
      [
        2015,
        9
      ],
      [
        2015,
        10
      ],
      [
        2015,
        11
      ],
      [
        2015,
        12
      ],
      [
        2020,
        1
      ],
      [
        2020,
        2
      ],
      [
        2020,
        3
      ],
      [
        2020,
        4
      ],
      [
        2020,
        5
      ],
      [
        2020,
        6
      ],
      [
        2020,
        7
      ],
      [
        2020,
        8
      ],
      [
        2020,
        9
      ],
      [
        2020,
        10
      ],
      [
        2020,
        11
      ],
      [
        2020,
        12
      ]
    ],
    "n_spectral_bands": 7,
    "n_indices": 7,
    "n_dem_bands": 6,
    "n_features_total": 342,
    "grid": {
      "shape": [
        4849,
        9278
      ],
      "crs": "EPSG:4326",
      "bounds": [
        39.999733813632,
        36.19986016180642,
        42.50010457545027,
        37.50663940561509
      ],
      "transform": [
        0.00026949458523585647,
        0.0,
        39.999733813632,
        0.0,
        -0.00026949458523585647,
        37.50663940561509
      ],
      "pixel_size_m": 30.000137228455543
    }
  },
  "harran": {
    "composite_files": [
      "harran_2015_01.tif",
      "harran_2015_02.tif",
      "harran_2015_03.tif",
      "harran_2015_04.tif",
      "harran_2015_05.tif",
      "harran_2015_06.tif",
      "harran_2015_07.tif",
      "harran_2015_08.tif",
      "harran_2015_09.tif",
      "harran_2015_10.tif",
      "harran_2015_11.tif",
      "harran_2015_12.tif",
      "harran_2020_01.tif",
      "harran_2020_02.tif",
      "harran_2020_03.tif",
      "harran_2020_04.tif",
      "harran_2020_05.tif",
      "harran_2020_06.tif",
      "harran_2020_07.tif",
      "harran_2020_08.tif",
      "harran_2020_09.tif",
      "harran_2020_10.tif",
      "harran_2020_11.tif",
      "harran_2020_12.tif"
    ],
    "dem_file": "harran_dem.tif",
    "n_slots": 24,
    "slots": [
      [
        2015,
        1
      ],
      [
        2015,
        2
      ],
      [
        2015,
        3
      ],
      [
        2015,
        4
      ],
      [
        2015,
        5
      ],
      [
        2015,
        6
      ],
      [
        2015,
        7
      ],
      [
        2015,
        8
      ],
      [
        2015,
        9
      ],
      [
        2015,
        10
      ],
      [
        2015,
        11
      ],
      [
        2015,
        12
      ],
      [
        2020,
        1
      ],
      [
        2020,
        2
      ],
      [
        2020,
        3
      ],
      [
        2020,
        4
      ],
      [
        2020,
        5
      ],
      [
        2020,
        6
      ],
      [
        2020,
        7
      ],
      [
        2020,
        8
      ],
      [
        2020,
        9
      ],
      [
        2020,
        10
      ],
      [
        2020,
        11
      ],
      [
        2020,
        12
      ]
    ],
    "n_spectral_bands": 7,
    "n_indices": 7,
    "n_dem_bands": 6,
    "n_features_total": 342,
    "grid": {
      "shape": [
        2974,
        3711
      ],
      "crs": "EPSG:4326",
      "bounds": [
        38.59997893791696,
        36.39982514405143,
        39.600073343727225,
        37.20130204054286
      ],
      "transform": [
        0.00026949458523585647,
        0.0,
        38.59997893791696,
        0.0,
        -0.00026949458523585647,
        37.20130204054286
      ],
      "pixel_size_m": 30.000137228455543
    }
  },
  "konya": {
    "composite_files": [
      "konya_2015_01.tif",
      "konya_2015_02.tif",
      "konya_2015_03.tif",
      "konya_2015_04.tif",
      "konya_2015_05.tif",
      "konya_2015_06.tif",
      "konya_2015_07.tif",
      "konya_2015_08.tif",
      "konya_2015_09.tif",
      "konya_2015_10.tif",
      "konya_2015_11.tif",
      "konya_2015_12.tif",
      "konya_2020_01.tif",
      "konya_2020_02.tif",
      "konya_2020_03.tif",
      "konya_2020_04.tif",
      "konya_2020_05.tif",
      "konya_2020_06.tif",
      "konya_2020_07.tif",
      "konya_2020_08.tif",
      "konya_2020_09.tif",
      "konya_2020_10.tif",
      "konya_2020_11.tif",
      "konya_2020_12.tif"
    ],
    "dem_file": "konya_dem.tif",
    "n_slots": 24,
    "slots": [
      [
        2015,
        1
      ],
      [
        2015,
        2
      ],
      [
        2015,
        3
      ],
      [
        2015,
        4
      ],
      [
        2015,
        5
      ],
      [
        2015,
        6
      ],
      [
        2015,
        7
      ],
      [
        2015,
        8
      ],
      [
        2015,
        9
      ],
      [
        2015,
        10
      ],
      [
        2015,
        11
      ],
      [
        2015,
        12
      ],
      [
        2020,
        1
      ],
      [
        2020,
        2
      ],
      [
        2020,
        3
      ],
      [
        2020,
        4
      ],
      [
        2020,
        5
      ],
      [
        2020,
        6
      ],
      [
        2020,
        7
      ],
      [
        2020,
        8
      ],
      [
        2020,
        9
      ],
      [
        2020,
        10
      ],
      [
        2020,
        11
      ],
      [
        2020,
        12
      ]
    ],
    "n_spectral_bands": 7,
    "n_indices": 7,
    "n_dem_bands": 6,
    "n_features_total": 342,
    "grid": {
      "shape": [
        5582,
        7423
      ],
      "crs": "EPSG:4326",
      "bounds": [
        31.999787050905596,
        36.99998958537168,
        34.00024535711136,
        38.50430836015823
      ],
      "transform": [
        0.00026949458523585647,
        0.0,
        31.999787050905596,
        0.0,
        -0.00026949458523585647,
        38.50430836015823
      ],
      "pixel_size_m": 30.000137228455543
    }
  },
  "ic_anadolu_dogu": {
    "composite_files": [
      "ic_anadolu_dogu_2015_01.tif",
      "ic_anadolu_dogu_2015_02.tif",
      "ic_anadolu_dogu_2015_03.tif",
      "ic_anadolu_dogu_2015_04.tif",
      "ic_anadolu_dogu_2015_05.tif",
      "ic_anadolu_dogu_2015_06.tif",
      "ic_anadolu_dogu_2015_07.tif",
      "ic_anadolu_dogu_2015_08.tif",
      "ic_anadolu_dogu_2015_09.tif",
      "ic_anadolu_dogu_2015_10.tif",
      "ic_anadolu_dogu_2015_11.tif",
      "ic_anadolu_dogu_2015_12.tif",
      "ic_anadolu_dogu_2020_01.tif",
      "ic_anadolu_dogu_2020_02.tif",
      "ic_anadolu_dogu_2020_03.tif",
      "ic_anadolu_dogu_2020_04.tif",
      "ic_anadolu_dogu_2020_05.tif",
      "ic_anadolu_dogu_2020_06.tif",
      "ic_anadolu_dogu_2020_07.tif",
      "ic_anadolu_dogu_2020_08.tif",
      "ic_anadolu_dogu_2020_09.tif",
      "ic_anadolu_dogu_2020_10.tif",
      "ic_anadolu_dogu_2020_11.tif",
      "ic_anadolu_dogu_2020_12.tif"
    ],
    "dem_file": "ic_anadolu_dogu_dem.tif",
    "n_slots": 24,
    "slots": [
      [
        2015,
        1
      ],
      [
        2015,
        2
      ],
      [
        2015,
        3
      ],
      [
        2015,
        4
      ],
      [
        2015,
        5
      ],
      [
        2015,
        6
      ],
      [
        2015,
        7
      ],
      [
        2015,
        8
      ],
      [
        2015,
        9
      ],
      [
        2015,
        10
      ],
      [
        2015,
        11
      ],
      [
        2015,
        12
      ],
      [
        2020,
        1
      ],
      [
        2020,
        2
      ],
      [
        2020,
        3
      ],
      [
        2020,
        4
      ],
      [
        2020,
        5
      ],
      [
        2020,
        6
      ],
      [
        2020,
        7
      ],
      [
        2020,
        8
      ],
      [
        2020,
        9
      ],
      [
        2020,
        10
      ],
      [
        2020,
        11
      ],
      [
        2020,
        12
      ]
    ],
    "n_spectral_bands": 7,
    "n_indices": 7,
    "n_dem_bands": 6,
    "n_features_total": 342,
    "grid": {
      "shape": [
        7458,
        11133
      ],
      "crs": "EPSG:4326",
      "bounds": [
        33.99997586252612,
        37.999814496596706,
        37.00025907995691,
        40.009705113285726
      ],
      "transform": [
        0.00026949458523585647,
        0.0,
        33.99997586252612,
        0.0,
        -0.00026949458523585647,
        40.009705113285726
      ],
      "pixel_size_m": 30.000137228455543
    }
  },
  "guneydogu": {
    "composite_files": [
      "guneydogu_2015_01.tif",
      "guneydogu_2015_02.tif",
      "guneydogu_2015_03.tif",
      "guneydogu_2015_04.tif",
      "guneydogu_2015_05.tif",
      "guneydogu_2015_06.tif",
      "guneydogu_2015_07.tif",
      "guneydogu_2015_08.tif",
      "guneydogu_2015_09.tif",
      "guneydogu_2015_10.tif",
      "guneydogu_2015_11.tif",
      "guneydogu_2015_12.tif",
      "guneydogu_2020_01.tif",
      "guneydogu_2020_02.tif",
      "guneydogu_2020_03.tif",
      "guneydogu_2020_04.tif",
      "guneydogu_2020_05.tif",
      "guneydogu_2020_06.tif",
      "guneydogu_2020_07.tif",
      "guneydogu_2020_08.tif",
      "guneydogu_2020_09.tif",
      "guneydogu_2020_10.tif",
      "guneydogu_2020_11.tif",
      "guneydogu_2020_12.tif"
    ],
    "dem_file": "guneydogu_dem.tif",
    "n_slots": 24,
    "slots": [
      [
        2015,
        1
      ],
      [
        2015,
        2
      ],
      [
        2015,
        3
      ],
      [
        2015,
        4
      ],
      [
        2015,
        5
      ],
      [
        2015,
        6
      ],
      [
        2015,
        7
      ],
      [
        2015,
        8
      ],
      [
        2015,
        9
      ],
      [
        2015,
        10
      ],
      [
        2015,
        11
      ],
      [
        2015,
        12
      ],
      [
        2020,
        1
      ],
      [
        2020,
        2
      ],
      [
        2020,
        3
      ],
      [
        2020,
        4
      ],
      [
        2020,
        5
      ],
      [
        2020,
        6
      ],
      [
        2020,
        7
      ],
      [
        2020,
        8
      ],
      [
        2020,
        9
      ],
      [
        2020,
        10
      ],
      [
        2020,
        11
      ],
      [
        2020,
        12
      ]
    ],
    "n_spectral_bands": 7,
    "n_indices": 7,
    "n_dem_bands": 6,
    "n_features_total": 342,
    "grid": {
      "shape": [
        5592,
        9277
      ],
      "crs": "EPSG:4326",
      "bounds": [
        37.49990204098419,
        36.49980763517393,
        40.00000330821723,
        38.00682135581284
      ],
      "transform": [
        0.00026949458523585647,
        0.0,
        37.49990204098419,
        0.0,
        -0.00026949458523585647,
        38.00682135581284
      ],
      "pixel_size_m": 30.000137228455543
    }
  },
  "bati_anadolu": {
    "composite_files": [
      "bati_anadolu_2015_01.tif",
      "bati_anadolu_2015_02.tif",
      "bati_anadolu_2015_03.tif",
      "bati_anadolu_2015_04.tif",
      "bati_anadolu_2015_05.tif",
      "bati_anadolu_2015_06.tif",
      "bati_anadolu_2015_07.tif",
      "bati_anadolu_2015_08.tif",
      "bati_anadolu_2015_09.tif",
      "bati_anadolu_2015_10.tif",
      "bati_anadolu_2015_11.tif",
      "bati_anadolu_2015_12.tif",
      "bati_anadolu_2020_01.tif",
      "bati_anadolu_2020_02.tif",
      "bati_anadolu_2020_03.tif",
      "bati_anadolu_2020_04.tif",
      "bati_anadolu_2020_05.tif",
      "bati_anadolu_2020_06.tif",
      "bati_anadolu_2020_07.tif",
      "bati_anadolu_2020_08.tif",
      "bati_anadolu_2020_09.tif",
      "bati_anadolu_2020_10.tif",
      "bati_anadolu_2020_11.tif",
      "bati_anadolu_2020_12.tif"
    ],
    "dem_file": "bati_anadolu_dem.tif",
    "n_slots": 24,
    "slots": [
      [
        2015,
        1
      ],
      [
        2015,
        2
      ],
      [
        2015,
        3
      ],
      [
        2015,
        4
      ],
      [
        2015,
        5
      ],
      [
        2015,
        6
      ],
      [
        2015,
        7
      ],
      [
        2015,
        8
      ],
      [
        2015,
        9
      ],
      [
        2015,
        10
      ],
      [
        2015,
        11
      ],
      [
        2015,
        12
      ],
      [
        2020,
        1
      ],
      [
        2020,
        2
      ],
      [
        2020,
        3
      ],
      [
        2020,
        4
      ],
      [
        2020,
        5
      ],
      [
        2020,
        6
      ],
      [
        2020,
        7
      ],
      [
        2020,
        8
      ],
      [
        2020,
        9
      ],
      [
        2020,
        10
      ],
      [
        2020,
        11
      ],
      [
        2020,
        12
      ]
    ],
    "n_spectral_bands": 7,
    "n_indices": 7,
    "n_dem_bands": 6,
    "n_features_total": 342,
    "grid": {
      "shape": [
        7458,
        11133
      ],
      "crs": "EPSG:4326",
      "bounds": [
        26.999854011024752,
        37.49990204098419,
        30.000137228455543,
        39.50979265767321
      ],
      "transform": [
        0.00026949458523585647,
        0.0,
        26.999854011024752,
        0.0,
        -0.00026949458523585647,
        39.50979265767321
      ],
      "pixel_size_m": 30.000137228455543
    }
  },
  "kuzey_irak": {
    "composite_files": [
      "kuzey_irak_2015_01.tif",
      "kuzey_irak_2015_02.tif",
      "kuzey_irak_2015_03.tif",
      "kuzey_irak_2015_04.tif",
      "kuzey_irak_2015_05.tif",
      "kuzey_irak_2015_06.tif",
      "kuzey_irak_2015_07.tif",
      "kuzey_irak_2015_08.tif",
      "kuzey_irak_2015_09.tif",
      "kuzey_irak_2015_10.tif",
      "kuzey_irak_2015_11.tif",
      "kuzey_irak_2015_12.tif",
      "kuzey_irak_2020_01.tif",
      "kuzey_irak_2020_02.tif",
      "kuzey_irak_2020_03.tif",
      "kuzey_irak_2020_04.tif",
      "kuzey_irak_2020_05.tif",
      "kuzey_irak_2020_06.tif",
      "kuzey_irak_2020_07.tif",
      "kuzey_irak_2020_08.tif",
      "kuzey_irak_2020_09.tif",
      "kuzey_irak_2020_10.tif",
      "kuzey_irak_2020_11.tif",
      "kuzey_irak_2020_12.tif"
    ],
    "dem_file": "kuzey_irak_dem.tif",
    "n_slots": 24,
    "slots": [
      [
        2015,
        1
      ],
      [
        2015,
        2
      ],
      [
        2015,
        3
      ],
      [
        2015,
        4
      ],
      [
        2015,
        5
      ],
      [
        2015,
        6
      ],
      [
        2015,
        7
      ],
      [
        2015,
        8
      ],
      [
        2015,
        9
      ],
      [
        2015,
        10
      ],
      [
        2015,
        11
      ],
      [
        2015,
        12
      ],
      [
        2020,
        1
      ],
      [
        2020,
        2
      ],
      [
        2020,
        3
      ],
      [
        2020,
        4
      ],
      [
        2020,
        5
      ],
      [
        2020,
        6
      ],
      [
        2020,
        7
      ],
      [
        2020,
        8
      ],
      [
        2020,
        9
      ],
      [
        2020,
        10
      ],
      [
        2020,
        11
      ],
      [
        2020,
        12
      ]
    ],
    "n_spectral_bands": 7,
    "n_indices": 7,
    "n_dem_bands": 6,
    "n_features_total": 342,
    "grid": {
      "shape": [
        5591,
        9277
      ],
      "crs": "EPSG:4326",
      "bounds": [
        41.99992262525252,
        35.4999827239489,
        44.500023892485565,
        37.00672695000257
      ],
      "transform": [
        0.00026949458523585647,
        0.0,
        41.99992262525252,
        0.0,
        -0.00026949458523585647,
        37.00672695000257
      ],
      "pixel_size_m": 30.000137228455543
    }
  }
}

BAND_NAMES_SPECTRAL = ['B1', 'B2', 'B3', 'B4', 'B5', 'B6', 'B7']
BAND_NAMES_INDICES = ['ndvi', 'ndwi', 'bsi', 'msavi',
                       'tc_brightness', 'tc_greenness', 'tc_wetness']
BAND_NAMES_DEM = ['elevation', 'slope', 'tpi_100m', 'tpi_300m', 'tpi_500m', 'tri']

REGIONS = list(FEATURE_REGISTRY.keys())


def get_region_config(region_name):
    """Return the full feature config of a region."""
    if region_name not in FEATURE_REGISTRY:
        raise ValueError(f'Unknown region: {region_name}. Valid: {REGIONS}')
    return FEATURE_REGISTRY[region_name]


def get_feature_names(region_name):
    """Full list of feature names for a region.
    Order: spectral bands for all slots, then indices for all slots, then DEM.
    """
    cfg = get_region_config(region_name)
    names = []
    # Spectral (slot × 7 bands)
    for yr, mo in cfg['slots']:
        for bn in BAND_NAMES_SPECTRAL:
            names.append(f'{bn}_{yr}_{mo:02d}')
    # Indices (slot × 7 indices)
    for yr, mo in cfg['slots']:
        for idx in BAND_NAMES_INDICES:
            names.append(f'{idx}_{yr}_{mo:02d}')
    # DEM (6)
    for db in BAND_NAMES_DEM:
        names.append(db)
    assert len(names) == cfg['n_features_total'], \
        f'Mismatch: {len(names)} vs {cfg["n_features_total"]}'
    return names


def get_composite_path(region_name, year, month, comp_dir):
    """Full path of the composite file for a given slot."""
    return os.path.join(comp_dir, f'{region_name}_{year}_{month:02d}.tif')


def get_dem_path(region_name, comp_dir):
    """Full path of the region's DEM file."""
    cfg = get_region_config(region_name)
    if cfg['dem_file']:
        return os.path.join(comp_dir, cfg['dem_file'])
    return None
