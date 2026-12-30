from pydantic import BaseModel, ConfigDict, field_serializer

from analog_daddy.units import Length, Temperature, Voltage, Width


class DefaultConfig(BaseModel):
    """
    Defaults used to describe the parameters used for sizing and sweeps.

    Examples
    --------
    >>> conf = DefaultConfig()
    >>> conf.min_length
    Length('45 nm')
    >>> conf.is_finfet
    False
    >>> conf.model_dump(context={"quantity_format": "str"})["min_width"]
    '90 nm'
    >>> conf.model_dump(context={"quantity_format": "str"})["is_finfet"]
    False
    """  # noqa: DOC601, DOC603

    model_config = ConfigDict(use_attribute_docstrings=True)

    vdd: Voltage = Voltage("900m")
    """Supply voltage."""

    is_finfet: bool = False
    """Technology permits integral multiples for length/width using stacking and multipliers."""

    min_length: Length = Length("45n")
    """The minimum length of your transistor."""

    max_length: Length = Length("10 um")
    """The maximum length of your transistor."""

    length_increment: Length = Length("10 nm")
    """The default increment of length (used only when ``is_finfet`` is False)."""

    min_width: Width = Width("90 nm")
    """The minimum width of single finger of your transistor."""

    max_width: Width = Width("1000 um")
    """The maximum width of a single finger of your transistor."""

    voltage_step: Voltage = Voltage("20 mV")
    """Defaults for voltage sweeps. Reducing step size won't improve accuracy."""

    @field_serializer("is_finfet")
    def _ser_bool_netcdf(self, value, info):
        """
        Cast bool to int when serializing to netCDF4.

        netCDF4 cannot store booleans as attributes. [Relevant xarray
        issue](https://github.com/pydata/xarray/issues/1500)
        """
        if isinstance(info.context, dict):
            netcdf: bool = info.context.get("netcdf", False)
            if netcdf:
                return int(value)
        return value

    def _display_(self):
        """Display in marimo notebooks."""
        return self.model_dump(context={"quantity_format": "str"})


class LUTMetadata(DefaultConfig):
    """
    Metadata to be saved alongside the LUT.

    Examples
    --------
    >>> conf = LUTMetadata(is_finfet=False)
    >>> conf.corner
    'tt'
    >>> conf.temperature
    Temperature('27 C')
    >>> conf.model_dump(context={"quantity_format": "str"})["temperature"]
    '27 C'
    >>> conf.model_dump(context={"quantity_format": "str"})["is_finfet"]
    False
    >>> attrs = conf.model_dump(
    ...     context={"quantity_format": "str", "netcdf": True}
    ... )
    >>> attrs["is_finfet"]
    0
    """  # noqa: DOC605

    info: str = "NCSU Free PDK 45nm"
    """Descriptive PDK name/information."""

    temperature: Temperature = Temperature(27)
    """Simulation temperature."""

    corner: str = "tt"
    """Process corner, e.g. tt, ss, ff."""

    width: Width = Width("32 um")
    """Transistor width used in the testbench."""
