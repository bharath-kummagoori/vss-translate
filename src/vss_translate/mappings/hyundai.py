"""Hyundai / Kia / Genesis signal mappings to COVESA VSS.

Based on publicly available information from opendbc and automotive research.
"""

from __future__ import annotations

from ..models import SignalMapping
from ._registry import register_brand

HYUNDAI_MAPPINGS: list[SignalMapping] = [
    # ── Speed & Motion ──
    SignalMapping(
        vss_path="Vehicle.Speed",
        oem_signal="HKG_ESC_VehicleSpeed",
        brand="hyundai",
        vss_unit="km/h", oem_unit="km/h",
        description="Vehicle speed from ESC",
        can_id=0x386,
    ),
    SignalMapping(
        vss_path="Vehicle.TraveledDistance",
        oem_signal="HKG_CLU_Odometer",
        brand="hyundai",
        vss_unit="km", oem_unit="km",
        description="Odometer",
    ),

    # ── Engine ──
    SignalMapping(
        vss_path="Vehicle.Powertrain.CombustionEngine.Speed",
        oem_signal="HKG_EMS_EngineRPM",
        brand="hyundai",
        vss_unit="rpm", oem_unit="rpm",
        description="Engine RPM",
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.CombustionEngine.ECT",
        oem_signal="HKG_EMS_CoolantTemp",
        brand="hyundai",
        vss_unit="celsius", oem_unit="celsius",
        description="Coolant temperature",
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.CombustionEngine.TPS",
        oem_signal="HKG_EMS_ThrottlePos",
        brand="hyundai",
        vss_unit="%", oem_unit="%",
        description="Throttle position",
    ),

    # ── Transmission ──
    SignalMapping(
        vss_path="Vehicle.Powertrain.Transmission.CurrentGear",
        oem_signal="HKG_TCU_CurrentGear",
        brand="hyundai",
        description="Current gear",
    ),

    # ── Fuel ──
    SignalMapping(
        vss_path="Vehicle.Powertrain.FuelSystem.Level",
        oem_signal="HKG_CLU_FuelLevel",
        brand="hyundai",
        vss_unit="%", oem_unit="%",
        description="Fuel level",
    ),

    # ── EV Battery (Ioniq, EV6, etc.) ──
    SignalMapping(
        vss_path="Vehicle.Powertrain.TractionBattery.StateOfCharge.Current",
        oem_signal="HKG_BMS_SOC",
        brand="hyundai",
        vss_unit="%", oem_unit="%",
        description="HV battery SOC",
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.TractionBattery.Range",
        oem_signal="HKG_BMS_ElectricRange",
        brand="hyundai",
        vss_unit="km", oem_unit="km",
        description="Electric range",
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.TractionBattery.Temperature.Average",
        oem_signal="HKG_BMS_PackTempAvg",
        brand="hyundai",
        vss_unit="celsius", oem_unit="celsius",
        description="Battery temperature",
    ),

    # ── Steering ──
    SignalMapping(
        vss_path="Vehicle.Chassis.SteeringWheel.Angle",
        oem_signal="HKG_MDPS_SteerAngle",
        brand="hyundai",
        vss_unit="degrees", oem_unit="degrees",
        description="Steering angle from MDPS",
    ),

    # ── Brakes ──
    SignalMapping(
        vss_path="Vehicle.Chassis.Brake.PedalPosition",
        oem_signal="HKG_ESC_BrakePedal",
        brand="hyundai",
        vss_unit="%", oem_unit="%",
        description="Brake pedal",
    ),

    # ── Tires ──
    SignalMapping(
        vss_path="Vehicle.Chassis.Axle.Row1.Wheel.Left.Tire.Pressure",
        oem_signal="HKG_TPMS_PressFL",
        brand="hyundai",
        vss_unit="kPa", oem_unit="kPa",
        description="FL tire pressure",
    ),
    SignalMapping(
        vss_path="Vehicle.Chassis.Axle.Row1.Wheel.Right.Tire.Pressure",
        oem_signal="HKG_TPMS_PressFR",
        brand="hyundai",
        vss_unit="kPa", oem_unit="kPa",
        description="FR tire pressure",
    ),
    SignalMapping(
        vss_path="Vehicle.Chassis.Axle.Row2.Wheel.Left.Tire.Pressure",
        oem_signal="HKG_TPMS_PressRL",
        brand="hyundai",
        vss_unit="kPa", oem_unit="kPa",
        description="RL tire pressure",
    ),
    SignalMapping(
        vss_path="Vehicle.Chassis.Axle.Row2.Wheel.Right.Tire.Pressure",
        oem_signal="HKG_TPMS_PressRR",
        brand="hyundai",
        vss_unit="kPa", oem_unit="kPa",
        description="RR tire pressure",
    ),

    # ── Doors ──
    SignalMapping(
        vss_path="Vehicle.Cabin.Door.Row1.Left.IsOpen",
        oem_signal="HKG_BCM_DoorOpenFL",
        brand="hyundai",
        description="Front left door",
    ),
    SignalMapping(
        vss_path="Vehicle.Cabin.Door.Row1.Right.IsOpen",
        oem_signal="HKG_BCM_DoorOpenFR",
        brand="hyundai",
        description="Front right door",
    ),

    # ── Exterior ──
    SignalMapping(
        vss_path="Vehicle.Exterior.AirTemperature",
        oem_signal="HKG_CLU_OutsideTemp",
        brand="hyundai",
        vss_unit="celsius", oem_unit="celsius",
        description="Outside temperature",
    ),

    # ── ADAS ──
    SignalMapping(
        vss_path="Vehicle.ADAS.CruiseControl.IsActive",
        oem_signal="HKG_SCC_Active",
        brand="hyundai",
        description="Smart cruise control active",
    ),
    SignalMapping(
        vss_path="Vehicle.ADAS.CruiseControl.SpeedSet",
        oem_signal="HKG_SCC_SetSpeed",
        brand="hyundai",
        vss_unit="km/h", oem_unit="km/h",
        description="SCC set speed",
    ),
]

register_brand("hyundai", HYUNDAI_MAPPINGS, aliases=["kia", "genesis", "hkg"])
