"""Volkswagen Group signal mappings to COVESA VSS.

Covers VW, Audi, Skoda, SEAT — they share the MQB/MLB platform CAN architecture.
Based on publicly available information from opendbc and automotive research.
"""

from __future__ import annotations

from ..models import SignalMapping
from ._registry import register_brand

VOLKSWAGEN_MAPPINGS: list[SignalMapping] = [
    # ── Speed & Motion ──
    SignalMapping(
        vss_path="Vehicle.Speed",
        oem_signal="VW_ESP_VehicleSpeed",
        brand="volkswagen",
        vss_unit="km/h", oem_unit="km/h",
        description="Vehicle speed from ESP module",
        can_id=0x0B2,
    ),
    SignalMapping(
        vss_path="Vehicle.TraveledDistance",
        oem_signal="VW_Kombi_Odometer",
        brand="volkswagen",
        vss_unit="km", oem_unit="km",
        description="Odometer",
    ),

    # ── Engine ──
    SignalMapping(
        vss_path="Vehicle.Powertrain.CombustionEngine.Speed",
        oem_signal="VW_Motor_EngineSpeed",
        brand="volkswagen",
        vss_unit="rpm", oem_unit="rpm",
        description="Engine RPM",
        can_id=0x280,
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.CombustionEngine.ECT",
        oem_signal="VW_Motor_CoolantTemp",
        brand="volkswagen",
        vss_unit="celsius", oem_unit="celsius",
        description="Coolant temperature",
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.CombustionEngine.TPS",
        oem_signal="VW_Motor_ThrottlePos",
        brand="volkswagen",
        vss_unit="%", oem_unit="%",
        description="Throttle position",
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.CombustionEngine.Torque",
        oem_signal="VW_Motor_EngineTorque",
        brand="volkswagen",
        vss_unit="Nm", oem_unit="Nm",
        description="Engine torque",
    ),

    # ── Transmission ──
    SignalMapping(
        vss_path="Vehicle.Powertrain.Transmission.CurrentGear",
        oem_signal="VW_Getriebe_CurrentGear",
        brand="volkswagen",
        description="Current gear",
    ),

    # ── Fuel ──
    SignalMapping(
        vss_path="Vehicle.Powertrain.FuelSystem.Level",
        oem_signal="VW_Kombi_FuelLevel",
        brand="volkswagen",
        vss_unit="%", oem_unit="%",
        description="Fuel level",
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.FuelSystem.Range",
        oem_signal="VW_Kombi_FuelRange",
        brand="volkswagen",
        vss_unit="km", oem_unit="km",
        description="Remaining range",
    ),

    # ── EV Battery (ID.3, ID.4, etc.) ──
    SignalMapping(
        vss_path="Vehicle.Powertrain.TractionBattery.StateOfCharge.Current",
        oem_signal="VW_BMS_BatterySOC",
        brand="volkswagen",
        vss_unit="%", oem_unit="%",
        description="HV battery SOC",
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.TractionBattery.Range",
        oem_signal="VW_BMS_ElectricRange",
        brand="volkswagen",
        vss_unit="km", oem_unit="km",
        description="Electric range",
    ),

    # ── Steering ──
    SignalMapping(
        vss_path="Vehicle.Chassis.SteeringWheel.Angle",
        oem_signal="VW_EPS_SteeringAngle",
        brand="volkswagen",
        vss_unit="degrees", oem_unit="degrees",
        description="Steering angle",
        can_id=0x0C2,
    ),

    # ── Brakes ──
    SignalMapping(
        vss_path="Vehicle.Chassis.Brake.PedalPosition",
        oem_signal="VW_ESP_BrakePedal",
        brand="volkswagen",
        vss_unit="%", oem_unit="%",
        description="Brake pedal position",
    ),

    # ── Tires ──
    SignalMapping(
        vss_path="Vehicle.Chassis.Axle.Row1.Wheel.Left.Tire.Pressure",
        oem_signal="VW_RDK_TirePressFL",
        brand="volkswagen",
        vss_unit="kPa", oem_unit="bar",
        conversion_factor=100.0,
        description="Front left tire pressure",
    ),
    SignalMapping(
        vss_path="Vehicle.Chassis.Axle.Row1.Wheel.Right.Tire.Pressure",
        oem_signal="VW_RDK_TirePressFR",
        brand="volkswagen",
        vss_unit="kPa", oem_unit="bar",
        conversion_factor=100.0,
        description="Front right tire pressure",
    ),
    SignalMapping(
        vss_path="Vehicle.Chassis.Axle.Row2.Wheel.Left.Tire.Pressure",
        oem_signal="VW_RDK_TirePressRL",
        brand="volkswagen",
        vss_unit="kPa", oem_unit="bar",
        conversion_factor=100.0,
        description="Rear left tire pressure",
    ),
    SignalMapping(
        vss_path="Vehicle.Chassis.Axle.Row2.Wheel.Right.Tire.Pressure",
        oem_signal="VW_RDK_TirePressRR",
        brand="volkswagen",
        vss_unit="kPa", oem_unit="bar",
        conversion_factor=100.0,
        description="Rear right tire pressure",
    ),

    # ── Lights ──
    SignalMapping(
        vss_path="Vehicle.Body.Lights.IsHighBeamOn",
        oem_signal="VW_Licht_HighBeam",
        brand="volkswagen",
        description="High beam",
    ),
    SignalMapping(
        vss_path="Vehicle.Body.Lights.IsLowBeamOn",
        oem_signal="VW_Licht_LowBeam",
        brand="volkswagen",
        description="Low beam",
    ),
    SignalMapping(
        vss_path="Vehicle.Body.Lights.IsLeftIndicatorOn",
        oem_signal="VW_Blinker_Links",
        brand="volkswagen",
        description="Left indicator",
    ),
    SignalMapping(
        vss_path="Vehicle.Body.Lights.IsRightIndicatorOn",
        oem_signal="VW_Blinker_Rechts",
        brand="volkswagen",
        description="Right indicator",
    ),

    # ── Doors ──
    SignalMapping(
        vss_path="Vehicle.Cabin.Door.Row1.Left.IsOpen",
        oem_signal="VW_ZV_DoorOpenFL",
        brand="volkswagen",
        description="Front left door open",
    ),
    SignalMapping(
        vss_path="Vehicle.Cabin.Door.Row1.Right.IsOpen",
        oem_signal="VW_ZV_DoorOpenFR",
        brand="volkswagen",
        description="Front right door open",
    ),

    # ── Exterior ──
    SignalMapping(
        vss_path="Vehicle.Exterior.AirTemperature",
        oem_signal="VW_Kombi_AussenTemp",
        brand="volkswagen",
        vss_unit="celsius", oem_unit="celsius",
        description="Outside temperature",
    ),

    # ── ADAS ──
    SignalMapping(
        vss_path="Vehicle.ADAS.CruiseControl.IsActive",
        oem_signal="VW_ACC_Active",
        brand="volkswagen",
        description="ACC active",
    ),
    SignalMapping(
        vss_path="Vehicle.ADAS.CruiseControl.SpeedSet",
        oem_signal="VW_ACC_SetSpeed",
        brand="volkswagen",
        vss_unit="km/h", oem_unit="km/h",
        description="ACC target speed",
    ),
]

register_brand("volkswagen", VOLKSWAGEN_MAPPINGS,
               aliases=["vw", "audi", "skoda", "seat", "cupra", "vag"])
