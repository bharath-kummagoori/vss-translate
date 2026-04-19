"""Mercedes-Benz signal mappings to COVESA VSS.

Based on publicly available information from:
- opendbc (comma.ai, MIT license) — CAN databases for various Mercedes models
- Public OBD-II documentation
- Publicly documented CAN signals from automotive research
- General naming conventions common to Mercedes vehicles

NOTE: This does NOT contain any proprietary or confidential data.
"""

from __future__ import annotations

from ..models import SignalMapping
from ._registry import register_brand

MERCEDES_MAPPINGS: list[SignalMapping] = [
    # ── Speed & Motion ──
    SignalMapping(
        vss_path="Vehicle.Speed",
        oem_signal="MB_ESP_VehicleSpeed",
        brand="mercedes",
        vss_unit="km/h", oem_unit="km/h",
        description="Vehicle speed from ESP module",
        can_id=0x200,
    ),
    SignalMapping(
        vss_path="Vehicle.TraveledDistance",
        oem_signal="MB_IC_Odometer",
        brand="mercedes",
        vss_unit="km", oem_unit="km",
        description="Odometer reading from instrument cluster",
    ),
    SignalMapping(
        vss_path="Vehicle.IsMoving",
        oem_signal="MB_ESP_VehicleMoving",
        brand="mercedes",
        description="Vehicle moving status",
    ),

    # ── Engine ──
    SignalMapping(
        vss_path="Vehicle.Powertrain.CombustionEngine.Speed",
        oem_signal="MB_ECM_EngineSpeed",
        brand="mercedes",
        vss_unit="rpm", oem_unit="rpm",
        description="Engine RPM from ECM",
        can_id=0x308,
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.CombustionEngine.ECT",
        oem_signal="MB_ECM_CoolantTemp",
        brand="mercedes",
        vss_unit="celsius", oem_unit="celsius",
        description="Engine coolant temperature",
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.CombustionEngine.EOT",
        oem_signal="MB_ECM_OilTemp",
        brand="mercedes",
        vss_unit="celsius", oem_unit="celsius",
        description="Engine oil temperature",
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.CombustionEngine.EngineLoad",
        oem_signal="MB_ECM_EngineLoad",
        brand="mercedes",
        vss_unit="%", oem_unit="%",
        description="Engine load percentage",
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.CombustionEngine.TPS",
        oem_signal="MB_ECM_ThrottlePos",
        brand="mercedes",
        vss_unit="%", oem_unit="%",
        description="Throttle position",
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.CombustionEngine.IsRunning",
        oem_signal="MB_ECM_EngineRunning",
        brand="mercedes",
        description="Engine running status",
    ),

    # ── Transmission ──
    SignalMapping(
        vss_path="Vehicle.Powertrain.Transmission.CurrentGear",
        oem_signal="MB_TCM_CurrentGear",
        brand="mercedes",
        description="Current selected gear",
        can_id=0x310,
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.Transmission.Temperature",
        oem_signal="MB_TCM_TransTemp",
        brand="mercedes",
        vss_unit="celsius", oem_unit="celsius",
        description="Transmission oil temperature",
    ),

    # ── Fuel ──
    SignalMapping(
        vss_path="Vehicle.Powertrain.FuelSystem.Level",
        oem_signal="MB_IC_FuelLevel",
        brand="mercedes",
        vss_unit="%", oem_unit="%",
        description="Fuel level percentage",
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.FuelSystem.Range",
        oem_signal="MB_IC_FuelRange",
        brand="mercedes",
        vss_unit="km", oem_unit="km",
        description="Remaining fuel range",
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.FuelSystem.InstantConsumption",
        oem_signal="MB_IC_InstFuelConsumption",
        brand="mercedes",
        vss_unit="l/100km", oem_unit="l/100km",
        description="Instantaneous fuel consumption",
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.FuelSystem.AverageConsumption",
        oem_signal="MB_IC_AvgFuelConsumption",
        brand="mercedes",
        vss_unit="l/100km", oem_unit="l/100km",
        description="Average fuel consumption",
    ),

    # ── EV / Hybrid Battery ──
    SignalMapping(
        vss_path="Vehicle.Powertrain.TractionBattery.StateOfCharge.Current",
        oem_signal="MB_HV_BatterySOC",
        brand="mercedes",
        vss_unit="%", oem_unit="%",
        description="High-voltage battery state of charge",
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.TractionBattery.StateOfHealth",
        oem_signal="MB_HV_BatterySOH",
        brand="mercedes",
        vss_unit="%", oem_unit="%",
        description="HV battery state of health",
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.TractionBattery.Range",
        oem_signal="MB_HV_ElectricRange",
        brand="mercedes",
        vss_unit="km", oem_unit="km",
        description="Remaining electric range",
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.TractionBattery.CurrentVoltage",
        oem_signal="MB_HV_BatteryVoltage",
        brand="mercedes",
        vss_unit="V", oem_unit="V",
        description="HV battery voltage",
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.TractionBattery.Temperature.Average",
        oem_signal="MB_HV_BatteryTempAvg",
        brand="mercedes",
        vss_unit="celsius", oem_unit="celsius",
        description="HV battery average temperature",
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.TractionBattery.IsCharging",
        oem_signal="MB_HV_ChargingActive",
        brand="mercedes",
        description="HV battery charging status",
    ),

    # ── Steering ──
    SignalMapping(
        vss_path="Vehicle.Chassis.SteeringWheel.Angle",
        oem_signal="MB_EPS_SteeringAngle",
        brand="mercedes",
        vss_unit="degrees", oem_unit="degrees",
        description="Steering wheel angle from EPS",
        can_id=0x002,
    ),

    # ── Brakes ──
    SignalMapping(
        vss_path="Vehicle.Chassis.Brake.PedalPosition",
        oem_signal="MB_ESP_BrakePedalPos",
        brand="mercedes",
        vss_unit="%", oem_unit="%",
        description="Brake pedal position",
    ),
    SignalMapping(
        vss_path="Vehicle.Chassis.Brake.IsDriverBraking",
        oem_signal="MB_ESP_BrakeActive",
        brand="mercedes",
        description="Driver is braking",
    ),

    # ── Accelerator ──
    SignalMapping(
        vss_path="Vehicle.Chassis.Accelerator.PedalPosition",
        oem_signal="MB_ECM_AcceleratorPos",
        brand="mercedes",
        vss_unit="%", oem_unit="%",
        description="Accelerator pedal position",
    ),

    # ── Tires ──
    SignalMapping(
        vss_path="Vehicle.Chassis.Axle.Row1.Wheel.Left.Tire.Pressure",
        oem_signal="MB_TPM_PressureFL",
        brand="mercedes",
        vss_unit="kPa", oem_unit="bar",
        conversion_factor=100.0,
        description="Front left tire pressure",
    ),
    SignalMapping(
        vss_path="Vehicle.Chassis.Axle.Row1.Wheel.Right.Tire.Pressure",
        oem_signal="MB_TPM_PressureFR",
        brand="mercedes",
        vss_unit="kPa", oem_unit="bar",
        conversion_factor=100.0,
        description="Front right tire pressure",
    ),
    SignalMapping(
        vss_path="Vehicle.Chassis.Axle.Row2.Wheel.Left.Tire.Pressure",
        oem_signal="MB_TPM_PressureRL",
        brand="mercedes",
        vss_unit="kPa", oem_unit="bar",
        conversion_factor=100.0,
        description="Rear left tire pressure",
    ),
    SignalMapping(
        vss_path="Vehicle.Chassis.Axle.Row2.Wheel.Right.Tire.Pressure",
        oem_signal="MB_TPM_PressureRR",
        brand="mercedes",
        vss_unit="kPa", oem_unit="bar",
        conversion_factor=100.0,
        description="Rear right tire pressure",
    ),

    # ── Lights ──
    SignalMapping(
        vss_path="Vehicle.Body.Lights.IsHighBeamOn",
        oem_signal="MB_SAM_HighBeam",
        brand="mercedes",
        description="High beam status",
    ),
    SignalMapping(
        vss_path="Vehicle.Body.Lights.IsLowBeamOn",
        oem_signal="MB_SAM_LowBeam",
        brand="mercedes",
        description="Low beam status",
    ),
    SignalMapping(
        vss_path="Vehicle.Body.Lights.IsLeftIndicatorOn",
        oem_signal="MB_SAM_TurnSignalLeft",
        brand="mercedes",
        description="Left turn indicator status",
    ),
    SignalMapping(
        vss_path="Vehicle.Body.Lights.IsRightIndicatorOn",
        oem_signal="MB_SAM_TurnSignalRight",
        brand="mercedes",
        description="Right turn indicator status",
    ),
    SignalMapping(
        vss_path="Vehicle.Body.Lights.IsHazardOn",
        oem_signal="MB_SAM_HazardLights",
        brand="mercedes",
        description="Hazard lights status",
    ),

    # ── Doors ──
    SignalMapping(
        vss_path="Vehicle.Cabin.Door.Row1.Left.IsOpen",
        oem_signal="MB_SAM_DoorOpenDriverFront",
        brand="mercedes",
        description="Driver front door open",
    ),
    SignalMapping(
        vss_path="Vehicle.Cabin.Door.Row1.Right.IsOpen",
        oem_signal="MB_SAM_DoorOpenPassengerFront",
        brand="mercedes",
        description="Passenger front door open",
    ),
    SignalMapping(
        vss_path="Vehicle.Cabin.Door.Row2.Left.IsOpen",
        oem_signal="MB_SAM_DoorOpenDriverRear",
        brand="mercedes",
        description="Driver rear door open",
    ),
    SignalMapping(
        vss_path="Vehicle.Cabin.Door.Row2.Right.IsOpen",
        oem_signal="MB_SAM_DoorOpenPassengerRear",
        brand="mercedes",
        description="Passenger rear door open",
    ),

    # ── Windows ──
    SignalMapping(
        vss_path="Vehicle.Cabin.Door.Row1.Left.Window.Position",
        oem_signal="MB_SAM_WindowPosFL",
        brand="mercedes",
        vss_unit="%", oem_unit="%",
        description="Driver front window position",
    ),

    # ── Trunk / Hood ──
    SignalMapping(
        vss_path="Vehicle.Body.Trunk.Rear.IsOpen",
        oem_signal="MB_SAM_TrunkOpen",
        brand="mercedes",
        description="Trunk open status",
    ),
    SignalMapping(
        vss_path="Vehicle.Body.Hood.IsOpen",
        oem_signal="MB_SAM_HoodOpen",
        brand="mercedes",
        description="Hood open status",
    ),

    # ── Seatbelts ──
    SignalMapping(
        vss_path="Vehicle.Cabin.Seat.Row1.Pos1.IsBelted",
        oem_signal="MB_SRS_DriverBeltFastened",
        brand="mercedes",
        description="Driver seatbelt fastened",
    ),
    SignalMapping(
        vss_path="Vehicle.Cabin.Seat.Row1.Pos2.IsBelted",
        oem_signal="MB_SRS_PassengerBeltFastened",
        brand="mercedes",
        description="Passenger seatbelt fastened",
    ),

    # ── Climate / HVAC ──
    SignalMapping(
        vss_path="Vehicle.Cabin.HVAC.IsAirConditioningActive",
        oem_signal="MB_HVAC_ACActive",
        brand="mercedes",
        description="AC compressor active",
    ),
    SignalMapping(
        vss_path="Vehicle.Cabin.HVAC.Station.Row1.Left.Temperature",
        oem_signal="MB_HVAC_TempDriverZone",
        brand="mercedes",
        vss_unit="celsius", oem_unit="celsius",
        description="Driver zone target temperature",
    ),
    SignalMapping(
        vss_path="Vehicle.Cabin.HVAC.Station.Row1.Right.Temperature",
        oem_signal="MB_HVAC_TempPassengerZone",
        brand="mercedes",
        vss_unit="celsius", oem_unit="celsius",
        description="Passenger zone target temperature",
    ),

    # ── Exterior ──
    SignalMapping(
        vss_path="Vehicle.Exterior.AirTemperature",
        oem_signal="MB_IC_OutsideTemp",
        brand="mercedes",
        vss_unit="celsius", oem_unit="celsius",
        description="Outside air temperature",
    ),

    # ── ADAS ──
    SignalMapping(
        vss_path="Vehicle.ADAS.CruiseControl.IsActive",
        oem_signal="MB_ACC_Active",
        brand="mercedes",
        description="Adaptive cruise control active",
    ),
    SignalMapping(
        vss_path="Vehicle.ADAS.CruiseControl.SpeedSet",
        oem_signal="MB_ACC_SetSpeed",
        brand="mercedes",
        vss_unit="km/h", oem_unit="km/h",
        description="Cruise control set speed",
    ),
    SignalMapping(
        vss_path="Vehicle.ADAS.ESC.IsEngaged",
        oem_signal="MB_ESP_ESCActive",
        brand="mercedes",
        description="Electronic Stability Control engaged",
    ),
    SignalMapping(
        vss_path="Vehicle.ADAS.ABS.IsEngaged",
        oem_signal="MB_ESP_ABSActive",
        brand="mercedes",
        description="ABS engaged",
    ),
]

register_brand("mercedes", MERCEDES_MAPPINGS, aliases=["mb", "mercedes-benz", "daimler", "merc"])
