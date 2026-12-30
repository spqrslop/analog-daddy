"""
Utilities to interface with LUT files.

>[!WARNING] >Unstable API.
"""

from xarray import DataTree

from analog_daddy.config import LUTMetadata


def prepare_attrs_for_netcdf(tree: DataTree) -> DataTree:
    """
    Prepares DataTree for netCDF4 export.

    Changes the metadata serialization options to ensure compliance with
    the netcdf backend. The implementation involves creating shallow
    copy of the tree. This allows changing the attributes, while sharing
    the underlying ``DataSet`` and ``DataArray``.

    References
    ----
    - [Discussion](https://github.com/pydata/xarray/issues/7093) about xarray types for netcdf attributes.
    """
    netcdf_tree = tree.copy(deep=False)
    netcdf_attrs = LUTMetadata.model_validate(tree.attrs).model_dump(
        context={
            "quantity_format": "str",
            "netcdf": True,
        }
    )
    netcdf_tree.attrs.update(netcdf_attrs)
    return netcdf_tree
