"""COVESA Vehicle Signal Specification (VSS) signal tree.

Based on the open COVESA VSS standard (https://github.com/COVESA/vehicle_signal_specification).
This module contains a curated subset of the most commonly used signals.
"""

from __future__ import annotations

from .models import DataType, SignalType, VSSSignal

# ──────────────────────────────────────────────────────────
#  VSS Signal Catalog — curated subset of COVESA VSS v4.x
# ──────────────────────────────────────────────────────────

VSS_SIGNALS: dict[str, VSSSignal] = {}


def _reg(path: str, desc: str = "", unit: str = "", data_type: DataType = DataType.FLOAT,
         signal_type: SignalType = SignalType.SENSOR,
         min_val: float | None = None, max_val: float | None = None) -> None:
    VSS_SIGNALS[path] = VSSSignal(
        path=path, description=desc, unit=unit, data_type=data_type,
        signal_type=signal_type, min_value=min_val, max_value=max_val,
    )


# ── Vehicle ──
_reg("Vehicle.Speed", "Vehicle speed", "km/h", min_val=0, max_val=400)
_reg("Vehicle.TraveledDistance", "Odometer reading", "km", min_val=0)
_reg("Vehicle.TripDuration", "Duration of current trip", "s", min_val=0)
_reg("Vehicle.TripMeterReading", "Trip meter", "km", min_val=0)
_reg("Vehicle.IsMoving", "Whether vehicle is moving", data_type=DataType.BOOL)
_reg("Vehicle.AverageSpeed", "Average speed for current trip", "km/h")
_reg("Vehicle.RoofLoad", "Roof load", "kg")

# ── Vehicle.Powertrain.CombustionEngine ──
_reg("Vehicle.Powertrain.CombustionEngine.Speed", "Engine RPM", "rpm", min_val=0, max_val=20000)
_reg("Vehicle.Powertrain.CombustionEngine.EngineLoad", "Engine load", "%", min_val=0, max_val=100)
_reg("Vehicle.Powertrain.CombustionEngine.Power", "Engine power output", "kW")
_reg("Vehicle.Powertrain.CombustionEngine.Torque", "Engine torque", "Nm")
_reg("Vehicle.Powertrain.CombustionEngine.ECT", "Engine coolant temperature", "celsius")
_reg("Vehicle.Powertrain.CombustionEngine.EOT", "Engine oil temperature", "celsius")
_reg("Vehicle.Powertrain.CombustionEngine.MAP", "Manifold absolute pressure", "kPa")
_reg("Vehicle.Powertrain.CombustionEngine.MAF", "Mass air flow", "g/s")
_reg("Vehicle.Powertrain.CombustionEngine.TPS", "Throttle position", "%", min_val=0, max_val=100)
_reg("Vehicle.Powertrain.CombustionEngine.EngineOilLevel", "Engine oil level", "mm")
_reg("Vehicle.Powertrain.CombustionEngine.IdleSpeed", "Idle speed", "rpm")
_reg("Vehicle.Powertrain.CombustionEngine.IsRunning", "Engine running", data_type=DataType.BOOL)

# ── Vehicle.Powertrain.Transmission ──
_reg("Vehicle.Powertrain.Transmission.CurrentGear", "Current gear", data_type=DataType.INT)
_reg("Vehicle.Powertrain.Transmission.GearCount", "Number of gears", data_type=DataType.INT,
     signal_type=SignalType.ATTRIBUTE)
_reg("Vehicle.Powertrain.Transmission.DriveType", "Drive type",
     data_type=DataType.STRING, signal_type=SignalType.ATTRIBUTE)
_reg("Vehicle.Powertrain.Transmission.TravelledDistance", "Transmission distance", "km")
_reg("Vehicle.Powertrain.Transmission.Temperature", "Transmission temperature", "celsius")
_reg("Vehicle.Powertrain.Transmission.ClutchWear", "Clutch wear", "%")
_reg("Vehicle.Powertrain.Transmission.Type", "Transmission type",
     data_type=DataType.STRING, signal_type=SignalType.ATTRIBUTE)

# ── Vehicle.Powertrain.FuelSystem ──
_reg("Vehicle.Powertrain.FuelSystem.Level", "Fuel level", "%", min_val=0, max_val=100)
_reg("Vehicle.Powertrain.FuelSystem.Range", "Remaining fuel range", "km", min_val=0)
_reg("Vehicle.Powertrain.FuelSystem.InstantConsumption", "Instant fuel consumption", "l/100km")
_reg("Vehicle.Powertrain.FuelSystem.AverageConsumption", "Average fuel consumption", "l/100km")
_reg("Vehicle.Powertrain.FuelSystem.TankCapacity", "Fuel tank capacity", "l",
     signal_type=SignalType.ATTRIBUTE)
_reg("Vehicle.Powertrain.FuelSystem.FuelType", "Fuel type",
     data_type=DataType.STRING, signal_type=SignalType.ATTRIBUTE)
_reg("Vehicle.Powertrain.FuelSystem.AbsoluteLevel", "Absolute fuel level", "l")

# ── Vehicle.Powertrain.TractionBattery (EV / Hybrid) ──
_reg("Vehicle.Powertrain.TractionBattery.StateOfCharge.Current", "Battery SOC", "%",
     min_val=0, max_val=100)
_reg("Vehicle.Powertrain.TractionBattery.StateOfCharge.Displayed", "Displayed SOC", "%")
_reg("Vehicle.Powertrain.TractionBattery.StateOfHealth", "Battery SOH", "%")
_reg("Vehicle.Powertrain.TractionBattery.Range", "EV range", "km", min_val=0)
_reg("Vehicle.Powertrain.TractionBattery.CurrentVoltage", "HV battery voltage", "V")
_reg("Vehicle.Powertrain.TractionBattery.CurrentCurrent", "HV battery current", "A")
_reg("Vehicle.Powertrain.TractionBattery.CurrentPower", "HV battery power", "kW")
_reg("Vehicle.Powertrain.TractionBattery.Temperature.Average", "Battery avg temperature", "celsius")
_reg("Vehicle.Powertrain.TractionBattery.Temperature.Min", "Battery min temperature", "celsius")
_reg("Vehicle.Powertrain.TractionBattery.Temperature.Max", "Battery max temperature", "celsius")
_reg("Vehicle.Powertrain.TractionBattery.GrossCapacity", "Battery gross capacity", "kWh",
     signal_type=SignalType.ATTRIBUTE)
_reg("Vehicle.Powertrain.TractionBattery.NetCapacity", "Battery net capacity", "kWh",
     signal_type=SignalType.ATTRIBUTE)
_reg("Vehicle.Powertrain.TractionBattery.NominalVoltage", "Battery nominal voltage", "V",
     signal_type=SignalType.ATTRIBUTE)
_reg("Vehicle.Powertrain.TractionBattery.IsCharging", "Battery charging", data_type=DataType.BOOL)
_reg("Vehicle.Powertrain.TractionBattery.ChargePortFlap", "Charge port flap status",
     data_type=DataType.STRING)
_reg("Vehicle.Powertrain.TractionBattery.Charging.ChargeRate", "Charging rate", "kW")
_reg("Vehicle.Powertrain.TractionBattery.Charging.TimeToComplete", "Time to full charge", "s")
_reg("Vehicle.Powertrain.TractionBattery.Charging.ChargeLimit", "Charge limit", "%",
     signal_type=SignalType.ACTUATOR)
_reg("Vehicle.Powertrain.TractionBattery.Charging.IsCharging", "Actively charging",
     data_type=DataType.BOOL)

# ── Vehicle.Powertrain.ElectricMotor ──
_reg("Vehicle.Powertrain.ElectricMotor.Speed", "Electric motor speed", "rpm")
_reg("Vehicle.Powertrain.ElectricMotor.Power", "Electric motor power", "kW")
_reg("Vehicle.Powertrain.ElectricMotor.Torque", "Electric motor torque", "Nm")
_reg("Vehicle.Powertrain.ElectricMotor.Temperature", "Electric motor temperature", "celsius")

# ── Vehicle.Chassis.SteeringWheel ──
_reg("Vehicle.Chassis.SteeringWheel.Angle", "Steering wheel angle", "degrees")
_reg("Vehicle.Chassis.SteeringWheel.Tilt", "Steering column tilt", "degrees",
     signal_type=SignalType.ACTUATOR)

# ── Vehicle.Chassis.Brake ──
_reg("Vehicle.Chassis.Brake.PedalPosition", "Brake pedal position", "%", min_val=0, max_val=100)
_reg("Vehicle.Chassis.Brake.IsDriverBraking", "Driver braking", data_type=DataType.BOOL)

# ── Vehicle.Chassis.Accelerator ──
_reg("Vehicle.Chassis.Accelerator.PedalPosition", "Accelerator pedal position", "%",
     min_val=0, max_val=100)

# ── Vehicle.Chassis.Axle.Row1.Wheel (Front) ──
for side in ("Left", "Right"):
    _reg(f"Vehicle.Chassis.Axle.Row1.Wheel.{side}.Tire.Pressure", f"Front {side.lower()} tire pressure", "kPa")
    _reg(f"Vehicle.Chassis.Axle.Row1.Wheel.{side}.Tire.Temperature", f"Front {side.lower()} tire temp", "celsius")
    _reg(f"Vehicle.Chassis.Axle.Row1.Wheel.{side}.Speed", f"Front {side.lower()} wheel speed", "km/h")
    _reg(f"Vehicle.Chassis.Axle.Row1.Wheel.{side}.Brake.PadWear", f"Front {side.lower()} brake pad wear", "%")

# ── Vehicle.Chassis.Axle.Row2.Wheel (Rear) ──
for side in ("Left", "Right"):
    _reg(f"Vehicle.Chassis.Axle.Row2.Wheel.{side}.Tire.Pressure", f"Rear {side.lower()} tire pressure", "kPa")
    _reg(f"Vehicle.Chassis.Axle.Row2.Wheel.{side}.Tire.Temperature", f"Rear {side.lower()} tire temp", "celsius")
    _reg(f"Vehicle.Chassis.Axle.Row2.Wheel.{side}.Speed", f"Rear {side.lower()} wheel speed", "km/h")
    _reg(f"Vehicle.Chassis.Axle.Row2.Wheel.{side}.Brake.PadWear", f"Rear {side.lower()} brake pad wear", "%")

# ── Vehicle.Body.Lights ──
_reg("Vehicle.Body.Lights.IsHighBeamOn", "High beam on", data_type=DataType.BOOL)
_reg("Vehicle.Body.Lights.IsLowBeamOn", "Low beam on", data_type=DataType.BOOL)
_reg("Vehicle.Body.Lights.IsFogFrontOn", "Front fog light on", data_type=DataType.BOOL)
_reg("Vehicle.Body.Lights.IsFogRearOn", "Rear fog light on", data_type=DataType.BOOL)
_reg("Vehicle.Body.Lights.IsHazardOn", "Hazard lights on", data_type=DataType.BOOL)
_reg("Vehicle.Body.Lights.IsLeftIndicatorOn", "Left indicator on", data_type=DataType.BOOL)
_reg("Vehicle.Body.Lights.IsRightIndicatorOn", "Right indicator on", data_type=DataType.BOOL)
_reg("Vehicle.Body.Lights.IsParking", "Parking lights on", data_type=DataType.BOOL)
_reg("Vehicle.Body.Lights.IsReverse", "Reverse lights on", data_type=DataType.BOOL)
_reg("Vehicle.Body.Lights.IsBrakeOn", "Brake lights on", data_type=DataType.BOOL)

# ── Vehicle.Body.Trunk ──
_reg("Vehicle.Body.Trunk.Rear.IsOpen", "Rear trunk open", data_type=DataType.BOOL)
_reg("Vehicle.Body.Trunk.Rear.IsLocked", "Rear trunk locked", data_type=DataType.BOOL)
_reg("Vehicle.Body.Trunk.Front.IsOpen", "Front trunk (frunk) open", data_type=DataType.BOOL)

# ── Vehicle.Body.Hood ──
_reg("Vehicle.Body.Hood.IsOpen", "Hood open", data_type=DataType.BOOL)

# ── Vehicle.Body.Horn ──
_reg("Vehicle.Body.Horn.IsActive", "Horn active", data_type=DataType.BOOL,
     signal_type=SignalType.ACTUATOR)

# ── Vehicle.Body.Windshield ──
_reg("Vehicle.Body.Windshield.Front.Wiping.IsWiping", "Front wipers active", data_type=DataType.BOOL)
_reg("Vehicle.Body.Windshield.Front.Wiping.Mode", "Wiper mode", data_type=DataType.STRING)
_reg("Vehicle.Body.Windshield.Front.WasherFluid.Level", "Washer fluid level", "%")
_reg("Vehicle.Body.Windshield.Front.IsHeatingOn", "Front windshield heating", data_type=DataType.BOOL)
_reg("Vehicle.Body.Windshield.Rear.Wiping.IsWiping", "Rear wiper active", data_type=DataType.BOOL)
_reg("Vehicle.Body.Windshield.Rear.IsHeatingOn", "Rear windshield heating", data_type=DataType.BOOL)

# ── Vehicle.Cabin.Door ──
for row, row_num in [("Row1", 1), ("Row2", 2)]:
    for side in ("Left", "Right"):
        prefix = f"Vehicle.Cabin.Door.{row}.{side}"
        pos = f"{'Front' if row_num == 1 else 'Rear'} {side.lower()}"
        _reg(f"{prefix}.IsOpen", f"{pos} door open", data_type=DataType.BOOL)
        _reg(f"{prefix}.IsLocked", f"{pos} door locked", data_type=DataType.BOOL)
        _reg(f"{prefix}.Window.Position", f"{pos} window position", "%")
        _reg(f"{prefix}.IsChildLockActive", f"{pos} child lock", data_type=DataType.BOOL)
        _reg(f"{prefix}.Window.IsOpen", f"{pos} window open", data_type=DataType.BOOL)

# ── Vehicle.Cabin.Seat ──
for row, row_num in [("Row1", 1), ("Row2", 2)]:
    for pos_idx, pos_name in [(1, "driver"), (2, "passenger")]:
        prefix = f"Vehicle.Cabin.Seat.{row}.Pos{pos_idx}"
        role = f"{'Front' if row_num == 1 else 'Rear'} {pos_name}"
        _reg(f"{prefix}.IsBelted", f"{role} seatbelt fastened", data_type=DataType.BOOL)
        _reg(f"{prefix}.IsOccupied", f"{role} seat occupied", data_type=DataType.BOOL)
        _reg(f"{prefix}.Heating", f"{role} seat heating level", data_type=DataType.INT,
             signal_type=SignalType.ACTUATOR)
        _reg(f"{prefix}.Position", f"{role} seat position", "mm",
             signal_type=SignalType.ACTUATOR)

# ── Vehicle.Cabin.HVAC ──
_reg("Vehicle.Cabin.HVAC.IsAirConditioningActive", "AC active", data_type=DataType.BOOL,
     signal_type=SignalType.ACTUATOR)
_reg("Vehicle.Cabin.HVAC.IsRecirculationActive", "Air recirculation", data_type=DataType.BOOL)
_reg("Vehicle.Cabin.HVAC.AmbientAirTemperature", "Ambient air temperature", "celsius")
_reg("Vehicle.Cabin.HVAC.Station.Row1.Left.Temperature", "Driver zone temperature", "celsius",
     signal_type=SignalType.ACTUATOR)
_reg("Vehicle.Cabin.HVAC.Station.Row1.Right.Temperature", "Passenger zone temperature", "celsius",
     signal_type=SignalType.ACTUATOR)
_reg("Vehicle.Cabin.HVAC.Station.Row1.Left.FanSpeed", "Driver zone fan speed", "%",
     signal_type=SignalType.ACTUATOR)

# ── Vehicle.Cabin.Infotainment ──
_reg("Vehicle.Cabin.Infotainment.Media.Volume", "Media volume", "%",
     signal_type=SignalType.ACTUATOR, min_val=0, max_val=100)
_reg("Vehicle.Cabin.Infotainment.Navigation.DestinationSet.Latitude", "Nav destination lat", "degrees")
_reg("Vehicle.Cabin.Infotainment.Navigation.DestinationSet.Longitude", "Nav destination lon", "degrees")

# ── Vehicle.Cabin.RearviewMirror ──
_reg("Vehicle.Cabin.RearviewMirror.DimmingLevel", "Rearview mirror dimming", "%")

# ── Vehicle.Exterior ──
_reg("Vehicle.Exterior.AirTemperature", "Outside air temperature", "celsius")
_reg("Vehicle.Exterior.Humidity", "Outside humidity", "%")
_reg("Vehicle.Exterior.LightIntensity", "Ambient light intensity", "lux")

# ── Vehicle.CurrentLocation ──
_reg("Vehicle.CurrentLocation.Latitude", "Current latitude", "degrees")
_reg("Vehicle.CurrentLocation.Longitude", "Current longitude", "degrees")
_reg("Vehicle.CurrentLocation.Altitude", "Current altitude", "m")
_reg("Vehicle.CurrentLocation.Heading", "Current heading", "degrees")
_reg("Vehicle.CurrentLocation.HorizontalAccuracy", "GPS horizontal accuracy", "m")
_reg("Vehicle.CurrentLocation.Timestamp", "Location timestamp", data_type=DataType.STRING)

# ── Vehicle.ADAS ──
_reg("Vehicle.ADAS.CruiseControl.IsActive", "Cruise control active", data_type=DataType.BOOL)
_reg("Vehicle.ADAS.CruiseControl.SpeedSet", "Cruise control set speed", "km/h")
_reg("Vehicle.ADAS.CruiseControl.IsAdaptive", "Adaptive cruise control", data_type=DataType.BOOL)
_reg("Vehicle.ADAS.LaneDepartureDetection.IsActive", "Lane departure active", data_type=DataType.BOOL)
_reg("Vehicle.ADAS.LaneDepartureDetection.IsWarning", "Lane departure warning", data_type=DataType.BOOL)
_reg("Vehicle.ADAS.ABS.IsActive", "ABS active", data_type=DataType.BOOL)
_reg("Vehicle.ADAS.ABS.IsEngaged", "ABS engaged", data_type=DataType.BOOL)
_reg("Vehicle.ADAS.TCS.IsActive", "Traction control active", data_type=DataType.BOOL)
_reg("Vehicle.ADAS.TCS.IsEngaged", "Traction control engaged", data_type=DataType.BOOL)
_reg("Vehicle.ADAS.ESC.IsActive", "ESC active", data_type=DataType.BOOL)
_reg("Vehicle.ADAS.ESC.IsEngaged", "ESC engaged", data_type=DataType.BOOL)
_reg("Vehicle.ADAS.EBA.IsActive", "Emergency brake assist active", data_type=DataType.BOOL)
_reg("Vehicle.ADAS.EBA.IsEngaged", "Emergency brake assist engaged", data_type=DataType.BOOL)
_reg("Vehicle.ADAS.ObstacleDetection.IsActive", "Obstacle detection active", data_type=DataType.BOOL)
_reg("Vehicle.ADAS.ObstacleDetection.DistanceToObject.Front", "Distance to front object", "m")

# ── Vehicle.OBD ──
_reg("Vehicle.OBD.Speed", "OBD vehicle speed", "km/h")
_reg("Vehicle.OBD.EngineSpeed", "OBD engine RPM", "rpm")
_reg("Vehicle.OBD.CoolantTemperature", "OBD coolant temperature", "celsius")
_reg("Vehicle.OBD.IntakeTemp", "OBD intake temperature", "celsius")
_reg("Vehicle.OBD.FuelLevel", "OBD fuel level", "%")
_reg("Vehicle.OBD.ThrottlePosition", "OBD throttle position", "%")
_reg("Vehicle.OBD.RunTime", "OBD runtime since engine start", "s")
_reg("Vehicle.OBD.DistanceWithMIL", "OBD distance with MIL on", "km")
_reg("Vehicle.OBD.BarometricPressure", "OBD barometric pressure", "kPa")
_reg("Vehicle.OBD.AmbientAirTemperature", "OBD ambient air temperature", "celsius")
_reg("Vehicle.OBD.DTCCount", "OBD DTC count", data_type=DataType.INT)
_reg("Vehicle.OBD.Status.DTCList", "OBD DTC list", data_type=DataType.STRING)
_reg("Vehicle.OBD.Status.IsMILOn", "OBD MIL indicator on", data_type=DataType.BOOL)
_reg("Vehicle.OBD.ControlModuleVoltage", "OBD control module voltage", "V")
_reg("Vehicle.OBD.FuelPressure", "OBD fuel rail pressure", "kPa")
_reg("Vehicle.OBD.MAF", "OBD mass air flow rate", "g/s")
_reg("Vehicle.OBD.EngineLoad", "OBD calculated engine load", "%")
_reg("Vehicle.OBD.O2.Bank1.Sensor1.Voltage", "OBD O2 sensor voltage B1S1", "V")

# ── Vehicle.VehicleIdentification ──
_reg("Vehicle.VehicleIdentification.VIN", "Vehicle Identification Number",
     data_type=DataType.STRING, signal_type=SignalType.ATTRIBUTE)
_reg("Vehicle.VehicleIdentification.Brand", "Vehicle brand",
     data_type=DataType.STRING, signal_type=SignalType.ATTRIBUTE)
_reg("Vehicle.VehicleIdentification.Model", "Vehicle model",
     data_type=DataType.STRING, signal_type=SignalType.ATTRIBUTE)
_reg("Vehicle.VehicleIdentification.Year", "Model year",
     data_type=DataType.INT, signal_type=SignalType.ATTRIBUTE)

# ── Vehicle.LowVoltageBattery ──
_reg("Vehicle.LowVoltageBattery.CurrentVoltage", "12V battery voltage", "V")
_reg("Vehicle.LowVoltageBattery.CurrentCurrent", "12V battery current", "A")

# Clean up helper
del _reg


# ──────────────────────────────────────────────────────────
#  Public API
# ──────────────────────────────────────────────────────────

def get_signal(path: str) -> VSSSignal | None:
    """Look up a VSS signal by its full path."""
    return VSS_SIGNALS.get(path)


def search_signals(query: str) -> list[VSSSignal]:
    """Search VSS signals by keyword (case-insensitive).

    Searches both the path and description.
    """
    query_lower = query.lower()
    results = []
    for signal in VSS_SIGNALS.values():
        if query_lower in signal.path.lower() or query_lower in signal.description.lower():
            results.append(signal)
    return results


def list_branches() -> list[str]:
    """List all top-level VSS branches (e.g., Powertrain, Chassis, Body)."""
    branches = set()
    for path in VSS_SIGNALS:
        parts = path.split(".")
        if len(parts) > 1:
            branches.add(parts[1])
    return sorted(branches)


def list_signals(branch: str | None = None) -> list[VSSSignal]:
    """List all signals, optionally filtered by branch."""
    if branch is None:
        return list(VSS_SIGNALS.values())
    return [s for s in VSS_SIGNALS.values() if s.branch == branch]
