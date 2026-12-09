import sys
import os

from datetime import datetime, timezone
from cftime import num2date, date2num
from netCDF4 import Dataset
import numpy as np

import pandas as pd
import sys

# load the global_attributes
global_attributes = pd.read_excel("global_attribute_table.xlsx")
#print("global_attributes:")
#print(global_attributes)

# load deployment_data
deployment_data = pd.read_csv("deployment-data.csv")
#print('deployment data:')
#print(deployment_data.head())

# Load the Excel file of SAZ data
file = sys.argv[1]
try:
    df = pd.read_excel(file,  sheet_name="netCDF_format")
except ValueError:
    df = pd.read_excel(file,  sheet_name="netcdf_format")

# View the first 5 rows
#print(df.head())

samples = ~df.sample_qc.isna()

#print("depths:")
#print(df.depth_nominal[samples])
#print()

# columns to process
exclude = [0, 1, 4, 5, 6, 9, 10, 11, 12]
data_df = df.iloc[:, [i for i in range(df.shape[1]) if i not in exclude]]

#print("data:")
#print(data_df)
#print()

sample_df = data_df[samples]

#print("samples:")
#print(sample_df)
#print()

unique_depths = df[samples].drop_duplicates(subset=["depth_nominal"]).depth_nominal

#print("unique depth:")
#print(unique_depths)
#print()

metadata = ~df.metadata.isna()

metadata_df = df[metadata]

#print("metadata:")
#print(metadata_df.head())

now_utc = datetime.now(timezone.utc)
ncTimeFormat = "%Y-%m-%dT%H:%M:%SZ"
ncFileFormat = "%Y%m%d"
now_str = now_utc.strftime(ncFileFormat)
deployment = metadata_df.iloc[2, 0]
print("deployment:", deployment)

this_deployment = deployment_data[deployment_data.cmdddname == deployment]
#print('this deployment', this_deployment)

# make a file for each depth
for depth in unique_depths:

    depth_df = df[df.depth_nominal == depth]
    #print()
    #print("sample mid-point:")
    #print(depth_df.loc[:, "sample mid-point"].values)

    times = depth_df.loc[:, "sample mid-point"].values

    t_start = times[0].strftime("%Y%m%d")
    t_end = times[-1].strftime("%Y%m%d")

    outputName = f"IMOS_DWM-SOTS_KF_{t_start}_SAZ47_FV01_{deployment}-McLane-PARFLUX-Mark78H-21-{depth}m_END-{t_end}-{now_str}.nc"

    print("output file : %s" % outputName)

    ds = Dataset(outputName, "w", format="NETCDF4_CLASSIC")

    # add global attributes from global_attributes file
    for a in global_attributes.itertuples():
        if a.deployment == "*" or a.deployment == deployment:
            # deal with types, datetimes are special
            if a.type == "STRING":
                if isinstance(a.value, datetime):
                    ds.setncattr(a.name.strip(), a.value.strftime(ncTimeFormat))
                else:
                    if isinstance(a.value, str):
                        ds.setncattr(a.name.strip(), a.value.strip())
                    else:
                        ds.setncattr(a.name.strip(), str(a.value))
            elif a.type == "FLOAT":
                ds.setncattr(a.name.strip(), float(a.value))

    deployment_start = datetime.strptime(this_deployment.cmddddateinposition.iloc[0], '%Y-%m-%d %H:%M:%S')
    deployment_end = datetime.strptime(this_deployment.cmddddateoutposition.iloc[0], '%Y-%m-%d %H:%M:%S')

    ds.time_deployment_start = deployment_start.strftime(ncTimeFormat)
    ds.time_deployment_end = deployment_end.strftime(ncTimeFormat)

    ds.deployment_code=deployment

    lat = float(this_deployment.cmdddlatitude.iloc[0])
    lon = float(this_deployment.cmdddlongitude.iloc[0])

    ds.geospatial_lat_max=lat
    ds.geospatial_lat_min=lat
    ds.geospatial_lat_units="degrees_north"
    ds.geospatial_lon_max=lon
    ds.geospatial_lon_min=lon
    ds.geospatial_lon_units="degrees_east"

    ds.geospatial_vertical_max=depth
    ds.geospatial_vertical_min=depth
    ds.geospatial_vertical_positive="down"
    ds.geospatial_vertical_units="metres"

    ds.history = datetime.now(timezone.utc).strftime("%y-%m-%d %H:%M:%S") + " processed from " + file + " by " + os.path.basename(__file__)

    ds.date_created=now_utc.strftime(ncTimeFormat)

    ds.createDimension("TIME", depth_df.loc[:, "sample mid-point"].shape[0])
    ds.createDimension("bnds", 2)

    var_time = ds.createVariable("TIME", "d", ("TIME",))
    var_time.setncattr("name", "time")
    var_time.standard_name="time"
    var_time.long_name="time of sample midpoint"
    var_time.units="days since 1950-01-01T00:00:00 UTC"
    var_time.axis="T"
    var_time.valid_min=10957.0
    var_time.valid_max=54787.0
    var_time.calendar="gregorian"
    var_time.ancillary_variables="TIME_bnds"

    var_time[:] = date2num(times, calendar="gregorian", units="days since 1950-01-01T00:00:00 UTC")

    ds.time_coverage_start=times[0].strftime(ncTimeFormat)
    ds.time_coverage_end=times[-1].strftime(ncTimeFormat)

    var_time_bnds = ds.createVariable("TIME_bnds", "d", ("TIME", "bnds"))
    var_time_bnds.setncattr("name", "time open, closed")
    var_time_bnds.long_name="time sample open, closed"
    var_time_bnds.units="days since 1950-01-01T00:00:00 UTC"
    var_time_bnds.axis="T"
    var_time_bnds.valid_min=10957.0
    var_time_bnds.valid_max=54787.0
    var_time_bnds.calendar="gregorian"

    t_open = date2num(depth_df.loc[:, "sample open"].values, calendar="gregorian", units="days since 1950-01-01T00:00:00 UTC")
    t_close = date2num(depth_df.loc[:, "sample close"].values, calendar="gregorian", units="days since 1950-01-01T00:00:00 UTC")
    time_bnds = np.array((t_open, t_close))

    var_time_bnds[:] = time_bnds.T

    var_nom = ds.createVariable("NOMINAL_DEPTH", "d")
    var_nom.axis="Z"
    var_nom.long_name="nominal depth"
    var_nom.positive="down"
    var_nom.reference_datum="sea surface"
    var_nom.standard_name="depth"
    var_nom.units="m"
    var_nom.valid_max=12000.0
    var_nom.valid_min=-5.0

    var_nom[:] = depth

    var_lat = ds.createVariable("LATITUDE", "d")
    var_lat.standard_name="latitude"
    var_lat.long_name="latitude of anchor"
    var_lat.units="degrees_north"
    var_lat.axis="Y"
    var_lat.valid_min=-90.0
    var_lat.valid_max=90.0
    var_lat.reference_datum="WGS84 coordinate reference system"
    var_lat.coordinate_reference_frame="urn:ogc:crs:EPSG::4326"
    var_lat[:] = lat

    var_lon = ds.createVariable("LONGITUDE", "d")
    var_lon.standard_name="longitude"
    var_lon.long_name="longitude of anchor"
    var_lon.units="degrees_east"
    var_lon.axis="X"
    var_lon.valid_min=-180.0
    var_lon.valid_max=180.0
    var_lon.reference_datum="WGS84 coordinate reference system"
    var_lon.coordinate_reference_frame="urn:ogc:crs:EPSG::4326"
    var_lon[:] = lon

    # for each variable in the samples

    for sample_hdr in sample_df:
        #print(sample_hdr)
        depth_sample_df = df[df['depth_nominal'] == depth]
        #print(depth_sample_df[sample_hdr])
        if sample_hdr != "depth_nominal":
            if sample_hdr.endswith("_qc"):
                qc_var_name = sample_hdr.replace("_qc", "_quality_control")
                #print("QC", qc_var_name)
                var_qc = ds.createVariable(qc_var_name, "i1", ("TIME",), fill_value=127)
                var_qc.long_name="quality flag for sample number"
                var_qc.quality_control_conventions="IMOS standard flags"
                var_qc.valid_min=0
                var_qc.valid_max=9
                var_qc.flag_values=np.array([0, 1, 2, 3, 4, 9], dtype='int8')
                var_qc.flag_meanings="unknown good_data probably_good_data probably_bad_data bad_data missing_value"

                super_var = ds.variables[sample_hdr.replace("_qc", "")]
                super_aux = qc_var_name
                if "ancillary_variables" in super_var.ncattrs():
                    super_aux = super_var.ancillary_variables + " " + super_aux

                super_var.ancillary_variables = super_aux

                var_qc[:] = depth_sample_df[sample_hdr].values

            elif sample_hdr.endswith("_uncertainty"):
                #print("uncertainty")
                var_unc = ds.createVariable(sample_hdr, "f4", ("TIME",), fill_value=np.nan)
                var_unc[:] = depth_sample_df[sample_hdr].values

                super_var = ds.variables[sample_hdr.replace("_uncertainty", "")]
                super_aux = qc_var_name
                if "ancillary_variables" in super_var.ncattrs():
                    super_aux = super_var.ancillary_variables + " " + super_aux

                super_var.ancillary_variables = super_aux

                var_unc.coordinates = "TIME LATITUDE LONGITUDE NOMINAL_DEPTH"
                var_unc.units = super_var.units
                var_unc.long_name = "uncertainty for " + super_var.long_name
                var_unc[:] = depth_sample_df[sample_hdr].values

            else:
                #print("Create variable", sample_hdr)
                var = ds.createVariable(sample_hdr, "f4", ("TIME",), fill_value=np.nan)

                # add variable metadata
                for (index, md) in metadata_df.iterrows():
                    if isinstance(md.metadata, str) and str(md[sample_hdr]) != 'nan':
                        md_depth = metadata_df['metadata_depth'][index]
                        md_value = md[sample_hdr]
                        #print(" ", md.metadata, md_value, type(md[sample_hdr]), 'depth', md_depth)
                        if str(md_depth) == 'nan' or md_depth == depth:
                            if isinstance(md[sample_hdr], str):
                                var.setncattr(md.metadata, md[sample_hdr])
                            if isinstance(md[sample_hdr], float):
                                var.setncattr(md.metadata, np.float32(md[sample_hdr]))
                            if isinstance(md[sample_hdr], int):
                                if md.metadata.startswith('valid'):
                                    var.setncattr(md.metadata, np.float32(md[sample_hdr]))
                                else:
                                    var.setncattr(md.metadata, str(md[sample_hdr]))
     
                var.coordinates = "TIME LATITUDE LONGITUDE NOMINAL_DEPTH"
                var[:] = depth_sample_df[sample_hdr].values

    # place sample metadata into the globals
    sample_md = metadata_df[["metadata", "metadata_depth", "sample"]]
    for index, md in sample_md.iterrows():
        if isinstance(md.metadata, str) and str(md.sample) != 'nan' and str(md['metadata']).startswith('comment') and str(md['sample']) != 'nan':
            md_value = md['sample']
            md_depth = md['metadata_depth']
            #print('depth', md_depth, depth)
            if str(md_depth) == 'nan' or md_depth == depth:
                #print(index, " global ", md.metadata, type(md_value), md_depth, md_value)
                if isinstance(md_value, str):
                    ds.setncattr(md.metadata, md_value)
                if isinstance(md_value, float):
                    ds.setncattr(md.metadata, np.float32(md_value))
                if isinstance(md_value, int):
                    if md.metadata.startswith('valid'):
                        ds.setncattr(md.metadata, np.float32(md_value))
                    else:
                        ds.setncattr(md.metadata, str(md_value))

