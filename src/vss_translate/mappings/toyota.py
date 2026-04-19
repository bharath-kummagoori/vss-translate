"""Toyota / Lexus signal mappings to COVESA VSS.

Based on publicly available information from opendbc and automotive research.
"""

from __future__ import annotations

from ..models import SignalMapping
from ._registry import register_brand

TOYOTA_MAPPINGS: list[SignalMapping] = [
    # ── Speed & Motion ──
    SignalMapping(
        vss_path="Vehicle.Speed",
        oem_signal="TOYOTA_VSC_Speed",
        brand="toyota",
        vss_unit="km/h", oem_unit="km/h",
        description="Vehicle speed from VSC",
        can_id=0x0B4,
    ),
    SignalMapping(
        vss_path="Vehicle.TraveledDistance",
        oem_signal="TOYOTA_METER_Odometer",
        brand="toyota",
        vss_unit="km", oem_unit="km",
        description="Odometer",
    ),

    # ── Engine ──
    SignalMapping(
        vss_path="Vehicle.Powertrain.CombustionEngine.Speed",
        oem_signal="TOYOTA_ECM_EngineRPM",
        brand="toyota",
        vss_unit="rpm", oem_unit="rpm",
        description="Engine speed",
        can_id=0x2C1,
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.CombustionEngine.ECT",
        oem_signal="TOYOTA_ECM_CoolantTemp",
        brand="toyota",
        vss_unit="celsius", oem_unit="celsius",
        description="Engine coolant temp",
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.CombustionEngine.TPS",
        oem_signal="TOYOTA_ECM_ThrottlePos",
        brand="toyota",
        vss_unit="%", oem_unit="%",
        description="Throttle position",
    ),

    # ── Transmission ──
    SignalMapping(
        vss_path="Vehicle.Powertrain.Transmission.CurrentGear",
        oem_signal="TOYOTA_ECT_Gear",
        brand="toyota",
        description="Current gear",
    ),

    # ── Fuel ──
    SignalMapping(
        vss_path="Vehicle.Powertrain.FuelSystem.Level",
        oem_signal="TOYOTA_METER_FuelLevel",
        brand="toyota",
        vss_unit="%", oem_unit="%",
        description="Fuel level",
    ),

    # ── Hybrid Battery ──
    SignalMapping(
        vss_path="Vehicle.Powertrain.TractionBattery.StateOfCharge.Current",
        oem_signal="TOYOTA_HV_BatterySOC",
        brand="toyota",
        vss_unit="%", oem_unit="%",
        description="Hybrid battery SOC",
    ),

    # ── Steering ──
    SignalMapping(
        vss_path="Vehicle.Chassis.SteeringWheel.Angle",
        oem_signal="TOYOTA_EPS_SteerAngle",
        brand="toyota",
        vss_unit="degrees", oem_unit="degrees",
        description="Steering angle",
        can_id=0x025,
    ),

    # ── Brakes ──
    SignalMapping(
        vss_path="Vehicle.Chassis.Brake.PedalPosition",
        oem_signal="TOYOTA_VSC_BrakePedal",
        brand="toyota",
        vss_unit="%", oem_unit="%",
        description="Brake pedal",
    ),

    # ── Tires ──
    SignalMapping(
        vss_path="Vehicle.Chassis.Axle.Row1.Wheel.Left.Tire.Pressure",
        oem_signal="TOYOTA_TPWS_PressFL",
        brand="toyota",
        vss_unit="kPa", oem_unit="kPa",
        description="FL tire pressure",
    ),
    SignalMapping(
        vss_path="Vehicle.Chassis.Axle.Row1.Wheel.Right.Tire.Pressure",
        oem_signal="TOYOTA_TPWS_PressFR",
        brand="toyota",
        vss_unit="kPa", oem_unit="kPa",
        description="FR tire pressure",
    ),
    SignalMapping(
        vss_path="Vehicle.Chassis.Axle.Row2.Wheel.Left.Tire.Pressure",
        oem_signal="TOYOTA_TPWS_PressRL",
        brand="toyota",
        vss_unit="kPa", oem_unit="kPa",
        description="RL tire pressure",
    ),
    SignalMapping(
        vss_path="Vehicle.Chassis.Axle.Row2.Wheel.Right.Tire.Pressure",
        oem_signal="TOYOTA_TPWS_PressRR",
        brand="toyota",
        vss_unit="kPa", oem_unit="kPa",
        description="RR tire pressure",
    ),

    # ── Doors ──
    SignalMapping(
        vss_path="Vehicle.Cabin.Door.Row1.Left.IsOpen",
        oem_signal="TOYOTA_BCM_DoorFL",
        brand="toyota",
        description="Front left door open",
    ),
    SignalMapping(
        vss_path="Vehicle.Cabin.Door.Row1.Right.IsOpen",
        oem_signal="TOYOTA_BCM_DoorFR",
        brand="toyota",
        description="Front right door open",
    ),

    # ── Lights ──
    SignalMapping(
        vss_path="Vehicle.Body.Lights.IsHighBeamOn",
        oem_signal="TOYOTA_BCM_HighBeam",
        brand="toyota",
        description="High beam",
    ),
    SignalMapping(
        vss_path="Vehicle.Body.Lights.IsLowBeamOn",
        oem_signal="TOYOTA_BCM_LowBeam",
        brand="toyota",
        description="Low beam",
    ),

    # ── Exterior ──
    SignalMapping(
        vss_path="Vehicle.Exterior.AirTemperature",
        oem_signal="TOYOTA_METER_OutsideTemp",
        brand="toyota",
        vss_unit="celsius", oem_unit="celsius",
        description="Outside temperature",
    ),

    # ── ADAS ──
    SignalMapping(
        vss_path="Vehicle.ADAS.CruiseControl.IsActive",
        oem_signal="TOYOTA_ACC_Active",
        brand="toyota",
        description="Adaptive cruise control active",
    ),
]

register_brand("toyota", TOYOTA_MAPPINGS, aliases=["lexus"])
