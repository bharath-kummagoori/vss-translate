"""OBD-II standard PID mappings to COVESA VSS.

OBD-II PIDs are defined in SAE J1979 and are universal across all OBD-II compliant
vehicles (post-1996 in USA, post-2001 in EU). This is the brand-agnostic baseline.
"""

from __future__ import annotations

from ..models import SignalMapping
from ._registry import register_brand

OBD2_MAPPINGS: list[SignalMapping] = [
    # ── Mode 01 Standard PIDs ──

    # PID 0x0C — Engine RPM
    SignalMapping(
        vss_path="Vehicle.Powertrain.CombustionEngine.Speed",
        oem_signal="OBD2_PID_0C_EngineRPM",
        brand="obd2",
        vss_unit="rpm", oem_unit="rpm",
        description="Engine RPM (PID 0x0C)",
    ),

    # PID 0x0D — Vehicle Speed
    SignalMapping(
        vss_path="Vehicle.Speed",
        oem_signal="OBD2_PID_0D_VehicleSpeed",
        brand="obd2",
        vss_unit="km/h", oem_unit="km/h",
        description="Vehicle speed (PID 0x0D)",
    ),

    # PID 0x05 — Engine Coolant Temperature
    SignalMapping(
        vss_path="Vehicle.Powertrain.CombustionEngine.ECT",
        oem_signal="OBD2_PID_05_CoolantTemp",
        brand="obd2",
        vss_unit="celsius", oem_unit="celsius",
        description="Engine coolant temperature (PID 0x05). Raw: value - 40",
    ),

    # PID 0x04 — Calculated Engine Load
    SignalMapping(
        vss_path="Vehicle.Powertrain.CombustionEngine.EngineLoad",
        oem_signal="OBD2_PID_04_EngineLoad",
        brand="obd2",
        vss_unit="%", oem_unit="%",
        description="Calculated engine load (PID 0x04)",
    ),

    # PID 0x11 — Throttle Position
    SignalMapping(
        vss_path="Vehicle.Powertrain.CombustionEngine.TPS",
        oem_signal="OBD2_PID_11_ThrottlePos",
        brand="obd2",
        vss_unit="%", oem_unit="%",
        description="Throttle position (PID 0x11)",
    ),

    # PID 0x0F — Intake Air Temperature
    SignalMapping(
        vss_path="Vehicle.OBD.IntakeTemp",
        oem_signal="OBD2_PID_0F_IntakeAirTemp",
        brand="obd2",
        vss_unit="celsius", oem_unit="celsius",
        description="Intake air temperature (PID 0x0F). Raw: value - 40",
    ),

    # PID 0x0B — Intake Manifold Absolute Pressure
    SignalMapping(
        vss_path="Vehicle.Powertrain.CombustionEngine.MAP",
        oem_signal="OBD2_PID_0B_IntakeMAP",
        brand="obd2",
        vss_unit="kPa", oem_unit="kPa",
        description="Intake manifold absolute pressure (PID 0x0B)",
    ),

    # PID 0x10 — Mass Air Flow Rate
    SignalMapping(
        vss_path="Vehicle.Powertrain.CombustionEngine.MAF",
        oem_signal="OBD2_PID_10_MAF",
        brand="obd2",
        vss_unit="g/s", oem_unit="g/s",
        description="Mass air flow rate (PID 0x10)",
    ),

    # PID 0x2F — Fuel Tank Level Input
    SignalMapping(
        vss_path="Vehicle.Powertrain.FuelSystem.Level",
        oem_signal="OBD2_PID_2F_FuelLevel",
        brand="obd2",
        vss_unit="%", oem_unit="%",
        description="Fuel tank level (PID 0x2F)",
    ),

    # PID 0x5C — Engine Oil Temperature
    SignalMapping(
        vss_path="Vehicle.Powertrain.CombustionEngine.EOT",
        oem_signal="OBD2_PID_5C_OilTemp",
        brand="obd2",
        vss_unit="celsius", oem_unit="celsius",
        description="Engine oil temperature (PID 0x5C). Raw: value - 40",
    ),

    # PID 0x1F — Run Time Since Engine Start
    SignalMapping(
        vss_path="Vehicle.OBD.RunTime",
        oem_signal="OBD2_PID_1F_RunTime",
        brand="obd2",
        vss_unit="s", oem_unit="s",
        description="Runtime since engine start (PID 0x1F)",
    ),

    # PID 0x33 — Barometric Pressure
    SignalMapping(
        vss_path="Vehicle.OBD.BarometricPressure",
        oem_signal="OBD2_PID_33_BaroPressure",
        brand="obd2",
        vss_unit="kPa", oem_unit="kPa",
        description="Barometric pressure (PID 0x33)",
    ),

    # PID 0x46 — Ambient Air Temperature
    SignalMapping(
        vss_path="Vehicle.Exterior.AirTemperature",
        oem_signal="OBD2_PID_46_AmbientTemp",
        brand="obd2",
        vss_unit="celsius", oem_unit="celsius",
        description="Ambient air temperature (PID 0x46). Raw: value - 40",
    ),

    # PID 0x42 — Control Module Voltage
    SignalMapping(
        vss_path="Vehicle.OBD.ControlModuleVoltage",
        oem_signal="OBD2_PID_42_ControlVoltage",
        brand="obd2",
        vss_unit="V", oem_unit="V",
        description="Control module voltage (PID 0x42)",
    ),

    # PID 0x0A — Fuel Pressure
    SignalMapping(
        vss_path="Vehicle.OBD.FuelPressure",
        oem_signal="OBD2_PID_0A_FuelPressure",
        brand="obd2",
        vss_unit="kPa", oem_unit="kPa",
        description="Fuel pressure (PID 0x0A). Raw: value * 3",
    ),

    # PID 0x14 — O2 Sensor B1S1 Voltage
    SignalMapping(
        vss_path="Vehicle.OBD.O2.Bank1.Sensor1.Voltage",
        oem_signal="OBD2_PID_14_O2_B1S1",
        brand="obd2",
        vss_unit="V", oem_unit="V",
        description="O2 sensor voltage Bank 1 Sensor 1 (PID 0x14)",
    ),

    # PID 0x01 — Monitor Status / MIL
    SignalMapping(
        vss_path="Vehicle.OBD.Status.IsMILOn",
        oem_signal="OBD2_PID_01_MILStatus",
        brand="obd2",
        description="Malfunction Indicator Lamp status (PID 0x01)",
    ),

    # PID 0x01 — DTC Count
    SignalMapping(
        vss_path="Vehicle.OBD.DTCCount",
        oem_signal="OBD2_PID_01_DTCCount",
        brand="obd2",
        description="Number of confirmed DTCs (PID 0x01)",
    ),

    # PID 0x31 — Distance Since Codes Cleared
    SignalMapping(
        vss_path="Vehicle.OBD.DistanceWithMIL",
        oem_signal="OBD2_PID_31_DistMIL",
        brand="obd2",
        vss_unit="km", oem_unit="km",
        description="Distance traveled with MIL on (PID 0x21) / since cleared (PID 0x31)",
    ),
]

register_brand("obd2", OBD2_MAPPINGS, aliases=["obd", "obdii", "obd-ii", "generic"])
