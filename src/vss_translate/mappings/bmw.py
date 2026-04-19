"""BMW signal mappings to COVESA VSS.

Based on publicly available information from:
- opendbc (comma.ai, MIT license) — CAN databases for BMW models
- Public OBD-II documentation
- Publicly documented CAN signals from automotive research
"""

from __future__ import annotations

from ..models import SignalMapping
from ._registry import register_brand

BMW_MAPPINGS: list[SignalMapping] = [
    # ── Speed & Motion ──
    SignalMapping(
        vss_path="Vehicle.Speed",
        oem_signal="BMW_DSC_VehicleSpeed",
        brand="bmw",
        vss_unit="km/h", oem_unit="km/h",
        description="Vehicle speed from DSC module",
        can_id=0x1A0,
    ),
    SignalMapping(
        vss_path="Vehicle.TraveledDistance",
        oem_signal="BMW_KOMBI_Odometer",
        brand="bmw",
        vss_unit="km", oem_unit="km",
        description="Odometer from instrument cluster",
    ),

    # ── Engine ──
    SignalMapping(
        vss_path="Vehicle.Powertrain.CombustionEngine.Speed",
        oem_signal="BMW_DME_EngineSpeed",
        brand="bmw",
        vss_unit="rpm", oem_unit="rpm",
        description="Engine RPM from DME",
        can_id=0x0A5,
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.CombustionEngine.ECT",
        oem_signal="BMW_DME_CoolantTemp",
        brand="bmw",
        vss_unit="celsius", oem_unit="celsius",
        description="Engine coolant temperature",
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.CombustionEngine.EOT",
        oem_signal="BMW_DME_OilTemp",
        brand="bmw",
        vss_unit="celsius", oem_unit="celsius",
        description="Engine oil temperature",
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.CombustionEngine.TPS",
        oem_signal="BMW_DME_ThrottlePosition",
        brand="bmw",
        vss_unit="%", oem_unit="%",
        description="Throttle position",
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.CombustionEngine.Torque",
        oem_signal="BMW_DME_EngineTorque",
        brand="bmw",
        vss_unit="Nm", oem_unit="Nm",
        description="Engine torque",
    ),

    # ── Transmission ──
    SignalMapping(
        vss_path="Vehicle.Powertrain.Transmission.CurrentGear",
        oem_signal="BMW_EGS_CurrentGear",
        brand="bmw",
        description="Current gear from EGS",
    ),

    # ── Fuel ──
    SignalMapping(
        vss_path="Vehicle.Powertrain.FuelSystem.Level",
        oem_signal="BMW_KOMBI_FuelLevel",
        brand="bmw",
        vss_unit="%", oem_unit="%",
        description="Fuel level",
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.FuelSystem.Range",
        oem_signal="BMW_KOMBI_FuelRange",
        brand="bmw",
        vss_unit="km", oem_unit="km",
        description="Remaining fuel range",
    ),

    # ── EV Battery ──
    SignalMapping(
        vss_path="Vehicle.Powertrain.TractionBattery.StateOfCharge.Current",
        oem_signal="BMW_SME_BatterySOC",
        brand="bmw",
        vss_unit="%", oem_unit="%",
        description="HV battery state of charge",
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.TractionBattery.Range",
        oem_signal="BMW_SME_ElectricRange",
        brand="bmw",
        vss_unit="km", oem_unit="km",
        description="Electric range",
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.TractionBattery.CurrentVoltage",
        oem_signal="BMW_SME_HVBatteryVoltage",
        brand="bmw",
        vss_unit="V", oem_unit="V",
        description="HV battery voltage",
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.TractionBattery.Temperature.Average",
        oem_signal="BMW_SME_BatteryTempAvg",
        brand="bmw",
        vss_unit="celsius", oem_unit="celsius",
        description="HV battery average temperature",
    ),

    # ── Steering ──
    SignalMapping(
        vss_path="Vehicle.Chassis.SteeringWheel.Angle",
        oem_signal="BMW_SAS_SteeringAngle",
        brand="bmw",
        vss_unit="degrees", oem_unit="degrees",
        description="Steering wheel angle from SAS",
        can_id=0x0C4,
    ),

    # ── Brakes ──
    SignalMapping(
        vss_path="Vehicle.Chassis.Brake.PedalPosition",
        oem_signal="BMW_DSC_BrakePedalPos",
        brand="bmw",
        vss_unit="%", oem_unit="%",
        description="Brake pedal position",
    ),

    # ── Tires ──
    SignalMapping(
        vss_path="Vehicle.Chassis.Axle.Row1.Wheel.Left.Tire.Pressure",
        oem_signal="BMW_RDC_PressFL",
        brand="bmw",
        vss_unit="kPa", oem_unit="kPa",
        description="Front left tire pressure",
    ),
    SignalMapping(
        vss_path="Vehicle.Chassis.Axle.Row1.Wheel.Right.Tire.Pressure",
        oem_signal="BMW_RDC_PressFR",
        brand="bmw",
        vss_unit="kPa", oem_unit="kPa",
        description="Front right tire pressure",
    ),
    SignalMapping(
        vss_path="Vehicle.Chassis.Axle.Row2.Wheel.Left.Tire.Pressure",
        oem_signal="BMW_RDC_PressRL",
        brand="bmw",
        vss_unit="kPa", oem_unit="kPa",
        description="Rear left tire pressure",
    ),
    SignalMapping(
        vss_path="Vehicle.Chassis.Axle.Row2.Wheel.Right.Tire.Pressure",
        oem_signal="BMW_RDC_PressRR",
        brand="bmw",
        vss_unit="kPa", oem_unit="kPa",
        description="Rear right tire pressure",
    ),

    # ── Lights ──
    SignalMapping(
        vss_path="Vehicle.Body.Lights.IsHighBeamOn",
        oem_signal="BMW_FRM_HighBeam",
        brand="bmw",
        description="High beam on",
    ),
    SignalMapping(
        vss_path="Vehicle.Body.Lights.IsLowBeamOn",
        oem_signal="BMW_FRM_LowBeam",
        brand="bmw",
        description="Low beam on",
    ),
    SignalMapping(
        vss_path="Vehicle.Body.Lights.IsLeftIndicatorOn",
        oem_signal="BMW_FRM_TurnLeft",
        brand="bmw",
        description="Left turn signal",
    ),
    SignalMapping(
        vss_path="Vehicle.Body.Lights.IsRightIndicatorOn",
        oem_signal="BMW_FRM_TurnRight",
        brand="bmw",
        description="Right turn signal",
    ),

    # ── Doors ──
    SignalMapping(
        vss_path="Vehicle.Cabin.Door.Row1.Left.IsOpen",
        oem_signal="BMW_CAS_DoorOpenFL",
        brand="bmw",
        description="Driver front door open",
    ),
    SignalMapping(
        vss_path="Vehicle.Cabin.Door.Row1.Right.IsOpen",
        oem_signal="BMW_CAS_DoorOpenFR",
        brand="bmw",
        description="Passenger front door open",
    ),
    SignalMapping(
        vss_path="Vehicle.Cabin.Door.Row2.Left.IsOpen",
        oem_signal="BMW_CAS_DoorOpenRL",
        brand="bmw",
        description="Rear left door open",
    ),
    SignalMapping(
        vss_path="Vehicle.Cabin.Door.Row2.Right.IsOpen",
        oem_signal="BMW_CAS_DoorOpenRR",
        brand="bmw",
        description="Rear right door open",
    ),

    # ── Trunk / Hood ──
    SignalMapping(
        vss_path="Vehicle.Body.Trunk.Rear.IsOpen",
        oem_signal="BMW_CAS_TrunkOpen",
        brand="bmw",
        description="Trunk open",
    ),
    SignalMapping(
        vss_path="Vehicle.Body.Hood.IsOpen",
        oem_signal="BMW_CAS_HoodOpen",
        brand="bmw",
        description="Hood open",
    ),

    # ── Climate ──
    SignalMapping(
        vss_path="Vehicle.Exterior.AirTemperature",
        oem_signal="BMW_KOMBI_OutsideTemp",
        brand="bmw",
        vss_unit="celsius", oem_unit="celsius",
        description="Outside temperature",
    ),
    SignalMapping(
        vss_path="Vehicle.Cabin.HVAC.IsAirConditioningActive",
        oem_signal="BMW_IHKA_ACCompressor",
        brand="bmw",
        description="AC compressor active",
    ),

    # ── ADAS ──
    SignalMapping(
        vss_path="Vehicle.ADAS.CruiseControl.IsActive",
        oem_signal="BMW_ACC_Active",
        brand="bmw",
        description="Active cruise control engaged",
    ),
    SignalMapping(
        vss_path="Vehicle.ADAS.CruiseControl.SpeedSet",
        oem_signal="BMW_ACC_SetSpeed",
        brand="bmw",
        vss_unit="km/h", oem_unit="km/h",
        description="Cruise control target speed",
    ),
]

register_brand("bmw", BMW_MAPPINGS, aliases=["bayerische"])
