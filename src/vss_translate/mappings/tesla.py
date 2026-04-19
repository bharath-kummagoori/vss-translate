"""Tesla signal mappings to COVESA VSS.

Based on publicly available information from:
- opendbc (comma.ai, MIT license) — Tesla Model 3/Y CAN databases
- Tesla Fleet API public documentation
- Publicly documented CAN signals from automotive research
"""

from __future__ import annotations

from ..models import SignalMapping
from ._registry import register_brand

TESLA_MAPPINGS: list[SignalMapping] = [
    # ── Speed & Motion ──
    SignalMapping(
        vss_path="Vehicle.Speed",
        oem_signal="TESLA_DI_vehicleSpeed",
        brand="tesla",
        vss_unit="km/h", oem_unit="mph",
        conversion_factor=1.60934,
        description="Vehicle speed from drive inverter",
        can_id=0x257,
    ),
    SignalMapping(
        vss_path="Vehicle.TraveledDistance",
        oem_signal="TESLA_UI_odometer",
        brand="tesla",
        vss_unit="km", oem_unit="mi",
        conversion_factor=1.60934,
        description="Odometer reading",
    ),

    # ── Electric Motor ──
    SignalMapping(
        vss_path="Vehicle.Powertrain.ElectricMotor.Speed",
        oem_signal="TESLA_DI_motorRPM",
        brand="tesla",
        vss_unit="rpm", oem_unit="rpm",
        description="Motor RPM",
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.ElectricMotor.Torque",
        oem_signal="TESLA_DI_torqueActual",
        brand="tesla",
        vss_unit="Nm", oem_unit="Nm",
        description="Motor torque",
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.ElectricMotor.Power",
        oem_signal="TESLA_DI_elecPower",
        brand="tesla",
        vss_unit="kW", oem_unit="kW",
        description="Electric power",
    ),

    # ── Battery ──
    SignalMapping(
        vss_path="Vehicle.Powertrain.TractionBattery.StateOfCharge.Current",
        oem_signal="TESLA_BMS_SOC",
        brand="tesla",
        vss_unit="%", oem_unit="%",
        description="Battery state of charge",
        can_id=0x292,
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.TractionBattery.StateOfCharge.Displayed",
        oem_signal="TESLA_UI_displaySOC",
        brand="tesla",
        vss_unit="%", oem_unit="%",
        description="Displayed battery SOC",
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.TractionBattery.Range",
        oem_signal="TESLA_UI_range",
        brand="tesla",
        vss_unit="km", oem_unit="mi",
        conversion_factor=1.60934,
        description="Estimated range",
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.TractionBattery.CurrentVoltage",
        oem_signal="TESLA_BMS_packVoltage",
        brand="tesla",
        vss_unit="V", oem_unit="V",
        description="Pack voltage",
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.TractionBattery.CurrentCurrent",
        oem_signal="TESLA_BMS_packCurrent",
        brand="tesla",
        vss_unit="A", oem_unit="A",
        description="Pack current",
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.TractionBattery.Temperature.Average",
        oem_signal="TESLA_BMS_packTempAvg",
        brand="tesla",
        vss_unit="celsius", oem_unit="celsius",
        description="Battery pack average temperature",
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.TractionBattery.Temperature.Min",
        oem_signal="TESLA_BMS_packTempMin",
        brand="tesla",
        vss_unit="celsius", oem_unit="celsius",
        description="Battery pack minimum temperature",
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.TractionBattery.Temperature.Max",
        oem_signal="TESLA_BMS_packTempMax",
        brand="tesla",
        vss_unit="celsius", oem_unit="celsius",
        description="Battery pack maximum temperature",
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.TractionBattery.IsCharging",
        oem_signal="TESLA_BMS_chargingStatus",
        brand="tesla",
        description="Charging active",
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.TractionBattery.Charging.ChargeRate",
        oem_signal="TESLA_CC_chargePower",
        brand="tesla",
        vss_unit="kW", oem_unit="kW",
        description="Charge power",
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.TractionBattery.Charging.TimeToComplete",
        oem_signal="TESLA_CC_timeToFull",
        brand="tesla",
        vss_unit="s", oem_unit="min",
        conversion_factor=60.0,
        description="Time to full charge",
    ),
    SignalMapping(
        vss_path="Vehicle.Powertrain.TractionBattery.Charging.ChargeLimit",
        oem_signal="TESLA_CC_chargeLimit",
        brand="tesla",
        vss_unit="%", oem_unit="%",
        description="Charge limit",
    ),

    # ── Steering ──
    SignalMapping(
        vss_path="Vehicle.Chassis.SteeringWheel.Angle",
        oem_signal="TESLA_EPAS_steeringAngle",
        brand="tesla",
        vss_unit="degrees", oem_unit="degrees",
        description="Steering wheel angle",
        can_id=0x129,
    ),

    # ── Brakes / Accelerator ──
    SignalMapping(
        vss_path="Vehicle.Chassis.Brake.PedalPosition",
        oem_signal="TESLA_DI_brakePedal",
        brand="tesla",
        vss_unit="%", oem_unit="%",
        description="Brake pedal position",
    ),
    SignalMapping(
        vss_path="Vehicle.Chassis.Accelerator.PedalPosition",
        oem_signal="TESLA_DI_accelPedal",
        brand="tesla",
        vss_unit="%", oem_unit="%",
        description="Accelerator pedal position",
    ),

    # ── Tires ──
    SignalMapping(
        vss_path="Vehicle.Chassis.Axle.Row1.Wheel.Left.Tire.Pressure",
        oem_signal="TESLA_TPMS_pressFL",
        brand="tesla",
        vss_unit="kPa", oem_unit="psi",
        conversion_factor=6.89476,
        description="Front left tire pressure",
    ),
    SignalMapping(
        vss_path="Vehicle.Chassis.Axle.Row1.Wheel.Right.Tire.Pressure",
        oem_signal="TESLA_TPMS_pressFR",
        brand="tesla",
        vss_unit="kPa", oem_unit="psi",
        conversion_factor=6.89476,
        description="Front right tire pressure",
    ),
    SignalMapping(
        vss_path="Vehicle.Chassis.Axle.Row2.Wheel.Left.Tire.Pressure",
        oem_signal="TESLA_TPMS_pressRL",
        brand="tesla",
        vss_unit="kPa", oem_unit="psi",
        conversion_factor=6.89476,
        description="Rear left tire pressure",
    ),
    SignalMapping(
        vss_path="Vehicle.Chassis.Axle.Row2.Wheel.Right.Tire.Pressure",
        oem_signal="TESLA_TPMS_pressRR",
        brand="tesla",
        vss_unit="kPa", oem_unit="psi",
        conversion_factor=6.89476,
        description="Rear right tire pressure",
    ),

    # ── Doors ──
    SignalMapping(
        vss_path="Vehicle.Cabin.Door.Row1.Left.IsOpen",
        oem_signal="TESLA_BCM_doorDriverOpen",
        brand="tesla",
        description="Driver door open",
    ),
    SignalMapping(
        vss_path="Vehicle.Cabin.Door.Row1.Right.IsOpen",
        oem_signal="TESLA_BCM_doorPassengerOpen",
        brand="tesla",
        description="Passenger door open",
    ),
    SignalMapping(
        vss_path="Vehicle.Body.Trunk.Rear.IsOpen",
        oem_signal="TESLA_BCM_trunkOpen",
        brand="tesla",
        description="Trunk open",
    ),
    SignalMapping(
        vss_path="Vehicle.Body.Trunk.Front.IsOpen",
        oem_signal="TESLA_BCM_frunkOpen",
        brand="tesla",
        description="Frunk open",
    ),

    # ── Lights ──
    SignalMapping(
        vss_path="Vehicle.Body.Lights.IsHighBeamOn",
        oem_signal="TESLA_BCM_highBeam",
        brand="tesla",
        description="High beam on",
    ),
    SignalMapping(
        vss_path="Vehicle.Body.Lights.IsLowBeamOn",
        oem_signal="TESLA_BCM_lowBeam",
        brand="tesla",
        description="Low beam on",
    ),

    # ── Climate ──
    SignalMapping(
        vss_path="Vehicle.Exterior.AirTemperature",
        oem_signal="TESLA_UI_outsideTemp",
        brand="tesla",
        vss_unit="celsius", oem_unit="celsius",
        description="Outside temperature",
    ),
    SignalMapping(
        vss_path="Vehicle.Cabin.HVAC.IsAirConditioningActive",
        oem_signal="TESLA_HVAC_compressorOn",
        brand="tesla",
        description="AC compressor active",
    ),

    # ── ADAS / Autopilot ──
    SignalMapping(
        vss_path="Vehicle.ADAS.CruiseControl.IsActive",
        oem_signal="TESLA_AP_autopilotActive",
        brand="tesla",
        description="Autopilot / TACC active",
    ),
    SignalMapping(
        vss_path="Vehicle.ADAS.CruiseControl.SpeedSet",
        oem_signal="TESLA_AP_setSpeed",
        brand="tesla",
        vss_unit="km/h", oem_unit="mph",
        conversion_factor=1.60934,
        description="Autopilot set speed",
    ),

    # ── Seatbelts ──
    SignalMapping(
        vss_path="Vehicle.Cabin.Seat.Row1.Pos1.IsBelted",
        oem_signal="TESLA_BCM_driverBuckled",
        brand="tesla",
        description="Driver seatbelt buckled",
    ),
]

register_brand("tesla", TESLA_MAPPINGS, aliases=["tsla"])
