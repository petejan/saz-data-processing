ds.abstract='Oceanographic and meteorological data from the Southern Ocean Time Series observatory in the Southern Ocean southwest of Tasmania.'
ds.acknowledgement='Any users of IMOS data are required to clearly acknowledge the source of the material derived from IMOS in the format: "Data was sourced from the Integrated Marine Observing System (IMOS) - IMOS is a national collaborative research infrastructure, supported by the Australian Government."'
ds.author='Cathryn Wynn-Edwards'
ds.author_email='cathryn.wynn-edwards@csiro.au'
ds.cdm_data_type='Station'
ds.citation='Integrated Marine Observing System. [year-of-data-download], [Title], [Data access URL], accessed [date- of-access]'
ds.comment_archive='zooplankton > 1mm archived, photos available on request, 3/10 of sample archived'
ds.comment_data_qc_report='Wynn-Edwards, CA, Davies, DM, Shadwick, EH, Trull, TW (2020) Southern Ocean Time Series. SOTS Quality assessment and control report. Sediment trap particle fluxes Version 1.0. CSIRO, Australia. DOI: 10.26198/5dfad21358a8d (http://dx.doi.org/10.26198/5dfad21358a8d)'
ds.comment_generating_script='SAZxls2trapNetCDF'
ds.comment_instrument='trap area, PARFLUX = 0.5 m^2, IRS = 0.16 m^2'
ds.comment_time='time is sample mid point'
ds.comment_uncertainty='Mass flux uncertainty estimates are based on weighing errors only (uniformly 0.06%), and do not include sample splitting errors (~3%) or trap collection efficiency variations. Chemical component flux uncertainty estimates combine the mass flux uncertainty and the analytical uncertainty for the component, based on variations in working standards and duplicate samples over long periods. These are uniformly 1.9% for PIC, 2.8% for POC, 2.1% for PC, 3.8% for PN, and 4.9% for BSi.  All uncertainty estimates are 95% confidence intervals (1.96 standard deviations). Further details are available in Wynn-Edwards et al., 2020'
ds.contributor_name='Gemma Woodward'
ds.contributor_role='sample processing'
ds.Conventions='CF-1.6,IMOS-1.4'
ds.data_centre='Australian Ocean Data Network (AODN)'
ds.data_centre_email='info@aodn.org.au'
ds.data_mode='D'
ds.date_created='2026-12-01T00:53:49Z'
ds.deployment_code='SAZ47-25-2023'
ds.disclaimer='Data, products and services from IMOS are provided "as is" without any warranty as to fitness for a particular purpose.'
ds.distribution_statement='Data may be re-used, provided that related metadata explaining the data has been reviewed by the user, and the data is appropriately acknowledged.
Data, products and services from IMOS are provided as is without any warranty as to fitness for a particular purpose.'
ds.featureType='timeSeries'
ds.file_version='Level 1 - Quality Controlled Data'
ds.geospatial_lat_max=-46.90882
ds.geospatial_lat_min=-46.90882
ds.geospatial_lat_units='degrees_north'
ds.geospatial_lon_max=141.69232
ds.geospatial_lon_min=141.69232
ds.geospatial_lon_units='degrees_east'
ds.geospatial_vertical_max=1000.0
ds.geospatial_vertical_min=1000.0
ds.geospatial_vertical_positive='down'
ds.geospatial_vertical_units='metres'
ds.history='2025-10-17 03:43:52 : created from : 2023_saz25_47_sed.xlsx datestamp : 2025-10-17 14:16:58
2026-12-01 00:53:49 : created from : 2023_saz25_47_sed.xlsx datestamp : 2026-12-01 10:48:05'
ds.institution='CSIRO; Australian Antarctic Program Partnership'
ds.institution_address='CSIRO Marine Laboratories, Castray Esp, Hobart, Tasmania 7001, Australia; 20 Castray Esplanade, Hobart Tasmania 7000, Australia'
ds.instrument='McLane-PARFLUX-Mark78H-21'
ds.instrument_serial_number='frame# 2241, controller# 11640-01 and Motor # 11640-01 Cup set Dx21'
ds.keywords='Oceans->Ocean Chemistry->Biogeochemical Cycles; mass_flux; SAL_BRINE; pH_BRINE; PC_mass_flux; PN_mass_flux; POC_mass_flux; PIC_mass_flux; BSi_mass_flux'
ds.license='http://creativecommons.org/licenses/by/4.0/'
ds.Metadata_Conventions='Unidata Dataset Discovery v1.0'
ds.Mooring='SAZ mooring'
ds.naming_authority='IMOS'
ds.platform_code='SAZ'
ds.platform_deployment_cruise_ExpoCode='096U20230510'
ds.platform_deployment_cruise_name='IN2023_V03'
ds.platform_deployment_ship_ICES='096U'
ds.platform_deployment_ship_name='RV Investigator'
ds.platform_recovery_cruise_ExpoCode='096U20240330'
ds.platform_recovery_cruise_name='IN2024_V02'
ds.platform_recovery_ship_ICES='096U'
ds.platform_recovery_ship_name='RV Investigator'
ds.principal_investigator='Elizabeth Shadwick'
ds.principal_investigator_email='Elizabeth.Shadwick@csiro.au'
ds.project='Integrated Marine Observing System (IMOS)'
ds.references='Particle flux QC report: http://www.imos.org.au http://dx.doi.org/10.26198/5dfad21358a8d; SOTS annual reports: https://catalogue-imos.aodn.org.au/geonetwork/srv/eng/catalog.search#/metadata/afc166ce-6b34-44d9-b64c-8bb10fd43a07'
ds.site_code='SOTS'
ds.source='Moorings'
ds.standard_name_vocabulary='NetCDF Climate and Forecast (CF) Metadata Convention Standard Name Table 67'
ds.time_coverage_end='2024-03-24T12:00:00Z'
ds.time_coverage_start='2023-05-29T12:00:00Z'
ds.time_deployment_end='2024-04-11T00:00:00Z'
ds.time_deployment_start='2023-05-18T00:00:00Z'
ds.title='Oceanographic and meteorological data from the Southern Ocean Time Series observatory in the Southern Ocean southwest of Tasmania.'
ds.voyage_deployment='https://www.cmar.csiro.au/data/trawler/survey_details.cfm?survey=IN2023_V03'
ds.voyage_deployment_start_date='10-May-2023'
ds.voyage_recovery='https://www.cmar.csiro.au/data/trawler/survey_details.cfm?survey=IN2024_V02'
ds.voyage_recovery_start_date='30-Mar-2024'

ds.createDimension('TIME')
ds.createDimension('bnds')

ds.createVariable('TIME')
ds.variables['TIME'].name='time'
ds.variables['TIME'].standard_name='time'
ds.variables['TIME'].long_name='time of sample midpoint'
ds.variables['TIME'].units='days since 1950-01-01T00:00:00 UTC'
ds.variables['TIME'].axis='T'
ds.variables['TIME'].valid_min=10957.0
ds.variables['TIME'].valid_max=54787.0
ds.variables['TIME'].calendar='gregorian'
ds.variables['TIME'].ancillary_variables='TIME_bnds'

ds.createVariable('TIME_bnds')
ds.variables['TIME_bnds'].name='time open, closed'
ds.variables['TIME_bnds'].long_name='time sample open, closed'
ds.variables['TIME_bnds'].units='days since 1950-01-01T00:00:00 UTC'
ds.variables['TIME_bnds'].axis='T'
ds.variables['TIME_bnds'].valid_min=10957.0
ds.variables['TIME_bnds'].valid_max=54787.0
ds.variables['TIME_bnds'].calendar='gregorian'

ds.createVariable('NOMINAL_DEPTH')
ds.variables['NOMINAL_DEPTH'].axis='Z'
ds.variables['NOMINAL_DEPTH'].long_name='nominal depth'
ds.variables['NOMINAL_DEPTH'].positive='down'
ds.variables['NOMINAL_DEPTH'].reference_datum='sea surface'
ds.variables['NOMINAL_DEPTH'].standard_name='depth'
ds.variables['NOMINAL_DEPTH'].units='m'
ds.variables['NOMINAL_DEPTH'].valid_max=12000.0
ds.variables['NOMINAL_DEPTH'].valid_min=-5.0

ds.createVariable('LATITUDE')
ds.variables['LATITUDE'].standard_name='latitude'
ds.variables['LATITUDE'].long_name='latitude of anchor'
ds.variables['LATITUDE'].units='degrees_north'
ds.variables['LATITUDE'].axis='Y'
ds.variables['LATITUDE'].valid_min=-90.0
ds.variables['LATITUDE'].valid_max=90.0
ds.variables['LATITUDE'].reference_datum='WGS84 coordinate reference system'
ds.variables['LATITUDE'].coordinate_reference_frame='urn:ogc:crs:EPSG::4326'

ds.createVariable('LONGITUDE')
ds.variables['LONGITUDE'].standard_name='longitude'
ds.variables['LONGITUDE'].long_name='longitude of anchor'
ds.variables['LONGITUDE'].units='degrees_east'
ds.variables['LONGITUDE'].axis='X'
ds.variables['LONGITUDE'].valid_min=-180.0
ds.variables['LONGITUDE'].valid_max=180.0
ds.variables['LONGITUDE'].reference_datum='WGS84 coordinate reference system'
ds.variables['LONGITUDE'].coordinate_reference_frame='urn:ogc:crs:EPSG::4326'

ds.createVariable('pressure_actual')
ds.variables['pressure_actual']._FillValue=nan
ds.variables['pressure_actual'].long_name='actual pressure'
ds.variables['pressure_actual'].units='dbar'
ds.variables['pressure_actual'].uncertainty='3'
ds.variables['pressure_actual'].comment='actual'
ds.variables['pressure_actual'].comment_method='pressure from nearest instrument on mooring, extrapolated to trap position'
ds.variables['pressure_actual'].valid_min=-2.0
ds.variables['pressure_actual'].valid_max=12000.0
ds.variables['pressure_actual'].coordinates='TIME LATITUDE LONGITUDE NOMINAL_DEPTH'

ds.createVariable('sample')
ds.variables['sample']._FillValue=nan
ds.variables['sample'].long_name='sample number'
ds.variables['sample'].units='1'
ds.variables['sample'].coordinates='TIME LATITUDE LONGITUDE NOMINAL_DEPTH'
ds.variables['sample'].ancillary_variables='sample_quality_control'

ds.createVariable('sample_quality_control')
ds.variables['sample_quality_control']._FillValue=127
ds.variables['sample_quality_control'].long_name='quality flag for sample number'
ds.variables['sample_quality_control'].quality_control_conventions='IMOS standard flags'
ds.variables['sample_quality_control'].valid_min=0
ds.variables['sample_quality_control'].valid_max=9
ds.variables['sample_quality_control'].flag_values=[0 1 2 3 4 9]
ds.variables['sample_quality_control'].flag_meanings='unknown good_data probably_good_data probably_bad_data bad_data missing_value'

ds.createVariable('mass_flux')
ds.variables['mass_flux']._FillValue=nan
ds.variables['mass_flux'].long_name='particulate total mass flux'
ds.variables['mass_flux'].units='mg m-2 d-1'
ds.variables['mass_flux'].relative_uncertainty='0.0006'
ds.variables['mass_flux'].comment='<1mm'
ds.variables['mass_flux'].comment_method='dry wt 60C'
ds.variables['mass_flux'].valid_min=-10.0
ds.variables['mass_flux'].valid_max=1000.0
ds.variables['mass_flux'].coordinates='TIME LATITUDE LONGITUDE NOMINAL_DEPTH'
ds.variables['mass_flux'].ancillary_variables='mass_flux_uncertainty mass_flux_quality_control'

ds.createVariable('mass_flux_uncertainty')
ds.variables['mass_flux_uncertainty']._FillValue=nan
ds.variables['mass_flux_uncertainty'].units='mg m-2 d-1'
ds.variables['mass_flux_uncertainty'].long_name='uncertainty for particulate total mass flux'

ds.createVariable('mass_flux_quality_control')
ds.variables['mass_flux_quality_control']._FillValue=127
ds.variables['mass_flux_quality_control'].long_name='quality flag for particulate total mass flux'
ds.variables['mass_flux_quality_control'].quality_control_conventions='IMOS standard flags'
ds.variables['mass_flux_quality_control'].valid_min=0
ds.variables['mass_flux_quality_control'].valid_max=9
ds.variables['mass_flux_quality_control'].flag_values=[0 1 2 3 4 9]
ds.variables['mass_flux_quality_control'].flag_meanings='unknown good_data probably_good_data probably_bad_data bad_data missing_value'

ds.createVariable('SAL_BRINE')
ds.variables['SAL_BRINE']._FillValue=nan
ds.variables['SAL_BRINE'].long_name='sample supernatant practical salinity'
ds.variables['SAL_BRINE'].units='1'
ds.variables['SAL_BRINE'].relative_uncertainty='0.022'
ds.variables['SAL_BRINE'].comment='supernatant'
ds.variables['SAL_BRINE'].comment_method='Supernatant salinity measured as conductivity on recovery as indicator of brine washout'
ds.variables['SAL_BRINE'].valid_min=20.0
ds.variables['SAL_BRINE'].valid_max=60.0
ds.variables['SAL_BRINE'].coordinates='TIME LATITUDE LONGITUDE NOMINAL_DEPTH'
ds.variables['SAL_BRINE'].ancillary_variables='SAL_BRINE_uncertainty SAL_BRINE_quality_control'

ds.createVariable('SAL_BRINE_uncertainty')
ds.variables['SAL_BRINE_uncertainty']._FillValue=nan
ds.variables['SAL_BRINE_uncertainty'].units='1'
ds.variables['SAL_BRINE_uncertainty'].long_name='uncertainty for sample supernatant practical salinity'

ds.createVariable('SAL_BRINE_quality_control')
ds.variables['SAL_BRINE_quality_control']._FillValue=127
ds.variables['SAL_BRINE_quality_control'].long_name='quality flag for sample supernatant practical salinity'
ds.variables['SAL_BRINE_quality_control'].quality_control_conventions='IMOS standard flags'
ds.variables['SAL_BRINE_quality_control'].valid_min=0
ds.variables['SAL_BRINE_quality_control'].valid_max=9
ds.variables['SAL_BRINE_quality_control'].flag_values=[0 1 2 3 4 9]
ds.variables['SAL_BRINE_quality_control'].flag_meanings='unknown good_data probably_good_data probably_bad_data bad_data missing_value'

ds.createVariable('pH_BRINE')
ds.variables['pH_BRINE']._FillValue=nan
ds.variables['pH_BRINE'].long_name='sample supernatant pH NBS scale'
ds.variables['pH_BRINE'].units='1'
ds.variables['pH_BRINE'].relative_uncertainty='0.029'
ds.variables['pH_BRINE'].comment='supernatant'
ds.variables['pH_BRINE'].comment_method='Supernatant pH measured potentiometrically on recovery as indicator of brine washout'
ds.variables['pH_BRINE'].valid_min=2.0
ds.variables['pH_BRINE'].valid_max=12.0
ds.variables['pH_BRINE'].coordinates='TIME LATITUDE LONGITUDE NOMINAL_DEPTH'
ds.variables['pH_BRINE'].ancillary_variables='pH_BRINE_uncertainty pH_BRINE_quality_control'

ds.createVariable('pH_BRINE_uncertainty')
ds.variables['pH_BRINE_uncertainty']._FillValue=nan
ds.variables['pH_BRINE_uncertainty'].units='1'
ds.variables['pH_BRINE_uncertainty'].long_name='uncertainty for sample supernatant pH NBS scale'

ds.createVariable('pH_BRINE_quality_control')
ds.variables['pH_BRINE_quality_control']._FillValue=127
ds.variables['pH_BRINE_quality_control'].long_name='quality flag for sample supernatant pH NBS scale'
ds.variables['pH_BRINE_quality_control'].quality_control_conventions='IMOS standard flags'
ds.variables['pH_BRINE_quality_control'].valid_min=0
ds.variables['pH_BRINE_quality_control'].valid_max=9
ds.variables['pH_BRINE_quality_control'].flag_values=[0 1 2 3 4 9]
ds.variables['pH_BRINE_quality_control'].flag_meanings='unknown good_data probably_good_data probably_bad_data bad_data missing_value'

ds.createVariable('PC_mass_flux')
ds.variables['PC_mass_flux']._FillValue=nan
ds.variables['PC_mass_flux'].long_name='particulate total carbon mass flux'
ds.variables['PC_mass_flux'].units='mg m-2 d-1'
ds.variables['PC_mass_flux'].relative_uncertainty='0.021'
ds.variables['PC_mass_flux'].comment='<1mm'
ds.variables['PC_mass_flux'].comment_method='elemental analyser total carbon'
ds.variables['PC_mass_flux'].valid_min=-1.0
ds.variables['PC_mass_flux'].valid_max=100.0
ds.variables['PC_mass_flux'].coordinates='TIME LATITUDE LONGITUDE NOMINAL_DEPTH'
ds.variables['PC_mass_flux'].ancillary_variables='PC_mass_flux_uncertainty PC_mass_flux_quality_control'

ds.createVariable('PC_mass_flux_uncertainty')
ds.variables['PC_mass_flux_uncertainty']._FillValue=nan
ds.variables['PC_mass_flux_uncertainty'].units='mg m-2 d-1'
ds.variables['PC_mass_flux_uncertainty'].long_name='uncertainty for particulate total carbon mass flux'

ds.createVariable('PC_mass_flux_quality_control')
ds.variables['PC_mass_flux_quality_control']._FillValue=127
ds.variables['PC_mass_flux_quality_control'].long_name='quality flag for particulate total carbon mass flux'
ds.variables['PC_mass_flux_quality_control'].quality_control_conventions='IMOS standard flags'
ds.variables['PC_mass_flux_quality_control'].valid_min=0
ds.variables['PC_mass_flux_quality_control'].valid_max=9
ds.variables['PC_mass_flux_quality_control'].flag_values=[0 1 2 3 4 9]
ds.variables['PC_mass_flux_quality_control'].flag_meanings='unknown good_data probably_good_data probably_bad_data bad_data missing_value'

ds.createVariable('PN_mass_flux')
ds.variables['PN_mass_flux']._FillValue=nan
ds.variables['PN_mass_flux'].long_name='particulate total nitrogen mass flux'
ds.variables['PN_mass_flux'].units='mg m-2 d-1'
ds.variables['PN_mass_flux'].relative_uncertainty='0.038'
ds.variables['PN_mass_flux'].comment='<1mm'
ds.variables['PN_mass_flux'].comment_method='elemental analyser total nitrogen'
ds.variables['PN_mass_flux'].valid_min=-1.0
ds.variables['PN_mass_flux'].valid_max=100.0
ds.variables['PN_mass_flux'].coordinates='TIME LATITUDE LONGITUDE NOMINAL_DEPTH'
ds.variables['PN_mass_flux'].ancillary_variables='PN_mass_flux_uncertainty PN_mass_flux_quality_control'

ds.createVariable('PN_mass_flux_uncertainty')
ds.variables['PN_mass_flux_uncertainty']._FillValue=nan
ds.variables['PN_mass_flux_uncertainty'].units='mg m-2 d-1'
ds.variables['PN_mass_flux_uncertainty'].long_name='uncertainty for particulate total nitrogen mass flux'

ds.createVariable('PN_mass_flux_quality_control')
ds.variables['PN_mass_flux_quality_control']._FillValue=127
ds.variables['PN_mass_flux_quality_control'].long_name='quality flag for particulate total nitrogen mass flux'
ds.variables['PN_mass_flux_quality_control'].quality_control_conventions='IMOS standard flags'
ds.variables['PN_mass_flux_quality_control'].valid_min=0
ds.variables['PN_mass_flux_quality_control'].valid_max=9
ds.variables['PN_mass_flux_quality_control'].flag_values=[0 1 2 3 4 9]
ds.variables['PN_mass_flux_quality_control'].flag_meanings='unknown good_data probably_good_data probably_bad_data bad_data missing_value'

ds.createVariable('POC_mass_flux')
ds.variables['POC_mass_flux']._FillValue=nan
ds.variables['POC_mass_flux'].long_name='particulate organic carbon mass flux'
ds.variables['POC_mass_flux'].units='mg m-2 d-1'
ds.variables['POC_mass_flux'].relative_uncertainty='0.028'
ds.variables['POC_mass_flux'].comment='<1mm'
ds.variables['POC_mass_flux'].comment_method='particulate total carbon minus particulate inorganic carbon'
ds.variables['POC_mass_flux'].valid_min=-1.0
ds.variables['POC_mass_flux'].valid_max=100.0
ds.variables['POC_mass_flux'].coordinates='TIME LATITUDE LONGITUDE NOMINAL_DEPTH'
ds.variables['POC_mass_flux'].ancillary_variables='POC_mass_flux_uncertainty POC_mass_flux_quality_control'

ds.createVariable('POC_mass_flux_uncertainty')
ds.variables['POC_mass_flux_uncertainty']._FillValue=nan
ds.variables['POC_mass_flux_uncertainty'].units='mg m-2 d-1'
ds.variables['POC_mass_flux_uncertainty'].long_name='uncertainty for particulate organic carbon mass flux'

ds.createVariable('POC_mass_flux_quality_control')
ds.variables['POC_mass_flux_quality_control']._FillValue=127
ds.variables['POC_mass_flux_quality_control'].long_name='quality flag for particulate organic carbon mass flux'
ds.variables['POC_mass_flux_quality_control'].quality_control_conventions='IMOS standard flags'
ds.variables['POC_mass_flux_quality_control'].valid_min=0
ds.variables['POC_mass_flux_quality_control'].valid_max=9
ds.variables['POC_mass_flux_quality_control'].flag_values=[0 1 2 3 4 9]
ds.variables['POC_mass_flux_quality_control'].flag_meanings='unknown good_data probably_good_data probably_bad_data bad_data missing_value'

ds.createVariable('PIC_mass_flux')
ds.variables['PIC_mass_flux']._FillValue=nan
ds.variables['PIC_mass_flux'].long_name='particulate inorganic carbon mass flux'
ds.variables['PIC_mass_flux'].units='mg m-2 d-1'
ds.variables['PIC_mass_flux'].relative_uncertainty='0.019'
ds.variables['PIC_mass_flux'].comment='<1mm'
ds.variables['PIC_mass_flux'].comment_method='closed system acidification and coulometry of evolved carbon dioxide'
ds.variables['PIC_mass_flux'].valid_min=-1.0
ds.variables['PIC_mass_flux'].valid_max=100.0
ds.variables['PIC_mass_flux'].coordinates='TIME LATITUDE LONGITUDE NOMINAL_DEPTH'
ds.variables['PIC_mass_flux'].ancillary_variables='PIC_mass_flux_uncertainty PIC_mass_flux_quality_control'

ds.createVariable('PIC_mass_flux_uncertainty')
ds.variables['PIC_mass_flux_uncertainty']._FillValue=nan
ds.variables['PIC_mass_flux_uncertainty'].units='mg m-2 d-1'
ds.variables['PIC_mass_flux_uncertainty'].long_name='uncertainty for particulate inorganic carbon mass flux'

ds.createVariable('PIC_mass_flux_quality_control')
ds.variables['PIC_mass_flux_quality_control']._FillValue=127
ds.variables['PIC_mass_flux_quality_control'].long_name='quality flag for particulate inorganic carbon mass flux'
ds.variables['PIC_mass_flux_quality_control'].quality_control_conventions='IMOS standard flags'
ds.variables['PIC_mass_flux_quality_control'].valid_min=0
ds.variables['PIC_mass_flux_quality_control'].valid_max=9
ds.variables['PIC_mass_flux_quality_control'].flag_values=[0 1 2 3 4 9]
ds.variables['PIC_mass_flux_quality_control'].flag_meanings='unknown good_data probably_good_data probably_bad_data bad_data missing_value'

ds.createVariable('BSi_mass_flux')
ds.variables['BSi_mass_flux']._FillValue=nan
ds.variables['BSi_mass_flux'].long_name='particulate biogenic silicon mass flux'
ds.variables['BSi_mass_flux'].units='mg m-2 d-1'
ds.variables['BSi_mass_flux'].relative_uncertainty='0.049'
ds.variables['BSi_mass_flux'].comment='<1mm'
ds.variables['BSi_mass_flux'].comment_method='alkaline digest and segmented-flow spectrometry'
ds.variables['BSi_mass_flux'].valid_min=-1.0
ds.variables['BSi_mass_flux'].valid_max=100.0
ds.variables['BSi_mass_flux'].coordinates='TIME LATITUDE LONGITUDE NOMINAL_DEPTH'
ds.variables['BSi_mass_flux'].ancillary_variables='BSi_mass_flux_uncertainty BSi_mass_flux_quality_control'

ds.createVariable('BSi_mass_flux_uncertainty')
ds.variables['BSi_mass_flux_uncertainty']._FillValue=nan
ds.variables['BSi_mass_flux_uncertainty'].units='mg m-2 d-1'
ds.variables['BSi_mass_flux_uncertainty'].long_name='uncertainty for particulate biogenic silicon mass flux'

ds.createVariable('BSi_mass_flux_quality_control')
ds.variables['BSi_mass_flux_quality_control']._FillValue=127
ds.variables['BSi_mass_flux_quality_control'].long_name='quality flag for particulate biogenic silicon mass flux'
ds.variables['BSi_mass_flux_quality_control'].quality_control_conventions='IMOS standard flags'
ds.variables['BSi_mass_flux_quality_control'].valid_min=0
ds.variables['BSi_mass_flux_quality_control'].valid_max=9
ds.variables['BSi_mass_flux_quality_control'].flag_values=[0 1 2 3 4 9]
ds.variables['BSi_mass_flux_quality_control'].flag_meanings='unknown good_data probably_good_data probably_bad_data bad_data missing_value'

