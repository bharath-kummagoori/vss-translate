"""Tests for brand auto-detection."""

from vss_translate.detector import BrandDetector


def test_detect_mercedes():
    d = BrandDetector()
    results = d.detect(["MB_ESP_VehicleSpeed", "MB_ECM_EngineSpeed", "MB_IC_FuelLevel"])
    assert len(results) > 0
    assert results[0].brand == "mercedes"


def test_detect_bmw():
    d = BrandDetector()
    result = d.detect_best(["BMW_DME_EngineSpeed", "BMW_DSC_VehicleSpeed"])
    assert result is not None
    assert result.brand == "bmw"


def test_detect_tesla():
    d = BrandDetector()
    result = d.detect_best(["TESLA_BMS_SOC", "TESLA_DI_vehicleSpeed", "TESLA_TPMS_pressFL"])
    assert result is not None
    assert result.brand == "tesla"


def test_detect_volkswagen():
    d = BrandDetector()
    result = d.detect_best(["VW_ESP_VehicleSpeed", "VW_Motor_EngineSpeed"])
    assert result is not None
    assert result.brand == "volkswagen"


def test_detect_hyundai():
    d = BrandDetector()
    result = d.detect_best(["HKG_ESC_VehicleSpeed", "HKG_EMS_EngineRPM"])
    assert result is not None
    assert result.brand == "hyundai"


def test_detect_toyota():
    d = BrandDetector()
    result = d.detect_best(["TOYOTA_VSC_Speed", "TOYOTA_ECM_EngineRPM"])
    assert result is not None
    assert result.brand == "toyota"


def test_detect_obd2():
    d = BrandDetector()
    result = d.detect_best(["OBD2_PID_0D_VehicleSpeed", "OBD2_PID_0C_EngineRPM"])
    assert result is not None
    assert result.brand == "obd2"


def test_detect_from_dict():
    d = BrandDetector()
    result = d.detect_best({"MB_ESP_VehicleSpeed": 120, "MB_ECM_EngineSpeed": 3500})
    assert result is not None
    assert result.brand == "mercedes"


def test_detect_empty():
    d = BrandDetector()
    assert d.detect_best([]) is None


def test_detect_unknown():
    d = BrandDetector()
    result = d.detect_best(["random_signal_abc", "another_unknown_xyz"])
    # May return None or very low confidence
    if result is not None:
        assert result.confidence < 0.5
