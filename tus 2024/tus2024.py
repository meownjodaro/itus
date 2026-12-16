# %%
# Libraries

import sys
from pathlib import Path
import hashlib
import os

try:
    print('ฅ₍^•⩊ •マⳊ :: checking if required libraries are installed...')
    import pandas as pd
    import numpy as np
    print('ฅ₍^•⩊ •マⳊ :: required libraries present!')
except ImportError as errd:
    print(f'ฅ₍^•⩊ •マⳊ :: Error -> {errd}')
    sys.exit()


# %%
# Function

# Convert time to and time from to activity duration (improved by Lumo)
def getduration(tusdataframe):
    
    """Fully vectorized version using pandas datetime parsing."""
    
    # Parse times to minutes directly
    # Extract hours and minutes using vectorized string methods
    hours_from = pd.to_numeric(tusdataframe['time_from'].str.split(':').str[0], errors='coerce')
    minutes_from = pd.to_numeric(tusdataframe['time_from'].str.split(':').str[1], errors='coerce')
    hours_to = pd.to_numeric(tusdataframe['time_to'].str.split(':').str[0], errors='coerce')
    minutes_to = pd.to_numeric(tusdataframe['time_to'].str.split(':').str[1], errors='coerce')
    
    # Convert to total minutes
    start_minutes = (hours_from * 60) + minutes_from
    end_minutes = (hours_to * 60) + minutes_to
    
    # Overnight detection: end < start AND both are valid
    overnight = start_minutes.notna() & end_minutes.notna() & (end_minutes < start_minutes)
    
    # Calculate duration with overnight correction
    duration = np.where(overnight, (end_minutes + 1440) - start_minutes, end_minutes - start_minutes)
    
    # Invalid if either endpoint is missing
    valid_pairs = start_minutes.notna() & end_minutes.notna()
    duration = np.where(valid_pairs, duration, np.nan)
    
    return duration

# From Lumo by Proton
def gen_huid(df, fsu_col='fsu', hh_col='houshold_nmbr'):
    """
    Generate Household Unique ID from FSU + household number.
    
    Args:
        df: DataFrame containing the columns
        fsu_col: Name of FSU column
        hh_col: Name of household number column
    
    Returns:
        String column: concatenation of fsu + padded household number
    """
    return df[fsu_col].astype(str) + df[hh_col].astype(str).str.zfill(2)

def gen_puid(df, fsu_col='fsu', hh_col='houshold_nmbr', member_col='hhmember_nmbr'):
    """
    Generate Person Unique ID from FSU + household + member number.
    
    Note: Not applicable for Level 1 & 3 (household-level data only)
    """
    return (df[fsu_col].astype(str) + 
            df[hh_col].astype(str).str.zfill(2) + 
            df[member_col].astype('Int64').astype(str).str.zfill(2))

def mod_nssregion(df, nssregcol='nssregion'):
    
    return df[nssregcol].str.zfill(3)

def mod_fodsubregion(df, fodcol='fodsubregion'):
    "Processes the FOD Sub-Region variable by converting all integer / float values to a 4 digit string and keeps string or alphanumeric values as-is"

    return df[fodcol].str.zfill(4)

# Generate hashes from files
# Source - https://stackoverflow.com/a/3431838
# Posted by quantumSoup, modified by community. See post 'Timeline' for change history
# Retrieved 2026-07-02, License - CC BY-SA 4.0
def dfcheck(df):
    hash_df = hashlib.sha1(pd.util.hash_pandas_object(df).values)
    return hash_df.hexdigest()


# %%
# Code block to take in TUS 2024 file location, read the files, and check files hashes
print('ฅ₍^•⩊ •マⳊ :: please enter folder location here:')

filelocation = Path(input())

try:
    rawhh = pd.read_stata(filelocation/"tus106HH.dta")
    rawper = pd.read_stata(filelocation/"tus106PER.dta")
    rawdates = pd.read_csv(filelocation/"TUS24DOS_DDMMYYYY.TXT", header=None)

    if dfcheck(rawhh)=='07d501794a3c7f6fd7f8dababd871df2e18e4f0a' and dfcheck(rawper)=='2d8b6007b312af3b76514e90a256cf219fe1484a' and dfcheck(rawdates)=='a5224b6b0013de2b281379a0a3b9859c4419e67b':
        print('ฅ₍^•⩊ •マⳊ :: files look good...')
        rawdates.columns = ['datestring']

    else:
        print('ฅ₍^•⩊ •マⳊ :: files do not look good! please download the files again and do not edit them!')
        sys.exit()

except Exception as errd: 
    print(f'ฅ₍^•⩊ •マⳊ :: failed to read files: {errd}')
    sys.exit()


# %%
# Code block to process household level data and dates

print("ฅ₍^•⩊ •マⳊ :: starting to process data...")

# Creating an empty dataframe and assigning columns from the household level data to it
#region
nhhdata = pd.DataFrame()

nhhdata['sch_id'] = rawhh['Schedule_ID']
nhhdata['fsu'] = rawhh['FSU_Serial_No']
nhhdata['sch'] = rawhh['Schedule']
nhhdata['survey_yr'] = rawhh['Survey_Year']
nhhdata['sector'] = rawhh['Sector']
nhhdata['nssregion'] = rawhh['NSS_Region']
nhhdata['district'] = rawhh['District']
nhhdata['stratum'] = rawhh['Stratum']
nhhdata['substratum'] = rawhh['Sub_Stratum']
nhhdata['subround'] = rawhh['Sub_Round']
nhhdata['fodsubregion'] = rawhh['FOD_Sub_Region']
nhhdata['houshold_nmbr'] = rawhh['Sample_HH_No']
nhhdata['informant_srlno'] = rawhh['Informant_SlNo']
nhhdata['infmnt_resp_code'] = rawhh['Response_Code']
nhhdata['srvy_code'] = rawhh['Survey_Code']
nhhdata['sub_casualtycode'] = rawhh['Reason_for_Substitution']
nhhdata['hhsize'] = rawhh['Household_Size']
nhhdata['relig'] = rawhh['Religion']
nhhdata['castegrp'] = rawhh['Social_Group']
nhhdata['landpossd'] = rawhh['Land_Possessed']
nhhdata['A_usualmnexp'] = rawhh['Exp_Purchase_A']
nhhdata['B_impvalmnhomstck'] = rawhh['Exp_Imputed_B']
nhhdata['C_impvalmninknd'] = rawhh['Exp_Imputed_C']
nhhdata['D_annuexponcloth'] = rawhh['Exp_Clothing_D']
nhhdata['E_annuexpondurbls'] = rawhh['Exp_Durables_E']
nhhdata['A+B+C+(D+E/12)_mnthlyexp'] = rawhh['Monthly_Exp_E_Total']
nhhdata['primsrc_cookng'] = rawhh['Energy_Cooking']
nhhdata['primsrc_lgtng'] = rawhh['Energy_Lighting']
nhhdata['type_washgfclth'] = rawhh['Clothes_Washing_Type']
nhhdata['type_swpngfflr'] = rawhh['Floor_Sweeping_Type']
nhhdata['type_dwlng'] = rawhh['Dwelling_Unit']
nhhdata['type_strctrdwlng'] = rawhh['Structure_Type']
nhhdata['any5yrplusneedspzcare'] = rawhh['Special_Care_Member']
nhhdata['5yrplusspzcareavlbl'] = rawhh['Care_Giver_Available']
nhhdata['canvasstime'] = rawhh['Time_to_Canvass']
nhhdata['nsc'] = rawhh['NSC']
nhhdata['mult'] = rawhh['MULT']

#endregion

del rawhh

# Extracting and attaching dates to the household level data
#region
nhhdata['datejoiner'] = nhhdata['sch_id'] + nhhdata['fsu'] + nhhdata['sch'] + nhhdata['survey_yr'] + nhhdata['sector'] + nhhdata['houshold_nmbr']

rawdates['dateofsurvey'] = rawdates['datestring'].str[-8:].apply(lambda row:row[0:2]+'-'+row[2:4]+'-'+row[4:])

rawdates['datejoiner'] = rawdates['datestring'].str[:-8]

nhhdata = pd.merge(nhhdata, rawdates[['datejoiner', 'dateofsurvey']], on='datejoiner')  

#endregion

del rawdates

# Assigning the columns datatypes
#region
for col in ['infmnt_resp_code', 'sub_casualtycode', 'relig', 'castegrp', 'landpossd', 'primsrc_cookng', 'primsrc_lgtng', 'type_washgfclth', 'type_swpngfflr', 'type_dwlng', 'type_strctrdwlng', 'any5yrplusneedspzcare', '5yrplusspzcareavlbl']:
    nhhdata.loc[nhhdata[col] == '', col] = np.nan

nhhdata = nhhdata.astype({'sch_id':'str', 'fsu':'float', 'sch':'float', 'survey_yr':'float', 'sector':'float', 'nssregion':'float', 'district':'float', 'stratum':'float', 'substratum':'float', 'subround':'float', 'fodsubregion':'float', 'houshold_nmbr':'float', 'informant_srlno':'float', 'infmnt_resp_code':'float', 'srvy_code':'float', 'sub_casualtycode':'float', 'hhsize':'Int64', 'relig':'float', 'castegrp':'float', 'landpossd':'float', 'A_usualmnexp':'Int64', 'B_impvalmnhomstck':'Int64', 'C_impvalmninknd':'Int64', 'D_annuexponcloth':'Int64', 'E_annuexpondurbls':'Int64', 'A+B+C+(D+E/12)_mnthlyexp':'Int64', 'primsrc_cookng':'float', 'primsrc_lgtng':'float', 'type_washgfclth':'float', 'type_swpngfflr':'float', 'type_dwlng':'float', 'type_strctrdwlng':'float', 'any5yrplusneedspzcare':'float', '5yrplusspzcareavlbl':'float', 'dateofsurvey':'str', 'canvasstime':'Int64', 'nsc':'Int64', 'mult':'Int64'}).astype({'fsu':'Int64', 'sch':'Int64', 'survey_yr':'Int64', 'sector':'Int64', 'nssregion':'Int64', 'district':'Int64', 'stratum':'Int64', 'substratum':'Int64', 'subround':'Int64', 'fodsubregion':'Int64', 'houshold_nmbr':'Int64', 'informant_srlno':'Int64', 'infmnt_resp_code':'Int64', 'srvy_code':'Int64', 'sub_casualtycode':'Int64', 'relig':'Int64', 'castegrp':'Int64', 'landpossd':'Int64', 'primsrc_cookng':'Int64', 'primsrc_lgtng':'Int64', 'type_washgfclth':'Int64', 'type_swpngfflr':'Int64', 'type_dwlng':'Int64', 'type_strctrdwlng':'Int64', 'any5yrplusneedspzcare':'Int64', '5yrplusspzcareavlbl':'Int64'}).astype({'fsu':'str', 'sch':'str', 'survey_yr':'str', 'sector':'str', 'nssregion':'str', 'district':'str', 'stratum':'str', 'substratum':'str', 'subround':'str', 'fodsubregion':'str', 'houshold_nmbr':'str', 'informant_srlno':'str', 'infmnt_resp_code':'str', 'srvy_code':'str', 'sub_casualtycode':'str', 'relig':'str', 'castegrp':'str', 'landpossd':'str', 'primsrc_cookng':'str', 'primsrc_lgtng':'str', 'type_washgfclth':'str', 'type_swpngfflr':'str', 'type_dwlng':'str', 'type_strctrdwlng':'str', 'any5yrplusneedspzcare':'str', '5yrplusspzcareavlbl':'str'})

#endregion

# Creating / modifying any relevant variables
#region
nhhdata['huid'] = gen_huid(nhhdata)

nhhdata['nssregion'] = mod_nssregion(nhhdata)

nhhdata['fodsubregion'] = mod_fodsubregion(nhhdata)
#endregion

nhhdata = nhhdata[['huid', 'sch_id', 'fsu', 'sch', 'survey_yr', 'sector', 'nssregion', 'district', 'stratum', 'substratum', 'subround', 'fodsubregion', 'houshold_nmbr', 'informant_srlno', 'infmnt_resp_code', 'srvy_code', 'sub_casualtycode', 'dateofsurvey', 'hhsize', 'relig', 'castegrp', 'landpossd', 'A_usualmnexp', 'B_impvalmnhomstck', 'C_impvalmninknd', 'D_annuexponcloth', 'E_annuexpondurbls', 'A+B+C+(D+E/12)_mnthlyexp', 'primsrc_cookng', 'primsrc_lgtng', 'type_washgfclth', 'type_swpngfflr', 'type_dwlng', 'type_strctrdwlng', 'any5yrplusneedspzcare', '5yrplusspzcareavlbl', 'canvasstime', 'nsc', 'mult']]

print("ฅ₍^•⩊ •マⳊ :: dataset 1/2 done")


# %%
# Code block to process person level data

# Creating an empty dataframe and assigning columns from the person level data to it
#region
nppdata = pd.DataFrame()

nppdata['sch_id'] = rawper['Schedule_ID']
nppdata['fsu'] = rawper['FSU_Serial_No']
nppdata['sch'] = rawper['Schedule']
nppdata['survey_yr'] = rawper['Survey_Year']
nppdata['sector'] = rawper['Sector']
nppdata['nssregion'] = rawper['NSS_Region']
nppdata['district'] = rawper['District']
nppdata['stratum'] = rawper['Stratum']
nppdata['substratum'] = rawper['Sub_Stratum']
nppdata['subround'] = rawper['Sub_Round']
nppdata['fodsubregion'] = rawper['FOD_Sub_Region']
nppdata['houshold_nmbr'] = rawper['Sample_HH_No']
nppdata['hhmember_nmbr'] = rawper['Person_Serial_No']
nppdata['relationtohead'] = rawper['Relation_to_Head']
nppdata['sex'] = rawper['Gender']
nppdata['age'] = rawper['Age']
nppdata['maritalstatus'] = rawper['Marital_Status']
nppdata['max_edu'] = rawper['Highest_Education']
nppdata['upa_code'] = rawper['Principal_Activity_Status']
nppdata['nic2008code'] = rawper['NIC_Industry_Code']
# nppdata['hhmember_nmbr'] = rawper['Member_Serial_No'] # removed as it is repeated
# nppdata['age'] = rawper['Member_Age'] # removed as it is repeated
nppdata['informant_srlno'] = rawper['Informant_Serial_No']
nppdata['informnt_sex'] = rawper['Informant_Gender']
nppdata['dayofweek'] = rawper['Day_of_Week']
nppdata['typeofday'] = rawper['Type_of_Day']
nppdata['mbr_resp_code'] = rawper['Response_Code']
# nppdata['hhmember_nmbr'] = rawper['Activity_Member_Serial_No'] # removed as it is repeated 
# nppdata['age'] = rawper['Activity_Member_Age'] # removed as it is repeated
nppdata['srlno_activity'] = rawper['Activity_Serial_No']
nppdata['time_from'] = rawper['Time_From']
nppdata['time_to'] = rawper['Time_To']
nppdata['wthr_multactvty'] = rawper['Multiple_Activity_Flag']
nppdata['wthr_simltnactvty'] = rawper['Simultaneous_Activity_Flag']
nppdata['wthr_majoractvty'] = rawper['Major_Activity_Flag']
nppdata['actvtycode'] = rawper['Activity_Code_3Digit']
nppdata['actvtylocation'] = rawper['Activity_Location']
nppdata['paidornot'] = rawper['Unpaid_Paid_Status']
nppdata['entrptype'] = rawper['Enterprise_Type']
nppdata['nsc'] = rawper['NSC']
nppdata['mult'] = rawper['MULT']

#endregion

del rawper

# Assigning the columns datatypes
#region
for col in ['upa_code', 'nic2008code', 'informant_srlno', 'informnt_sex', 'dayofweek', 'typeofday', 'mbr_resp_code', 'time_from', 'time_to', 'wthr_multactvty', 'wthr_simltnactvty', 'actvtycode', 'wthr_majoractvty', 'actvtylocation', 'paidornot', 'entrptype']:
    nppdata.loc[nppdata[col] == '', col] = np.nan

nppdata = nppdata.astype({'sch_id':'str', 'fsu':'float', 'sch':'float', 'survey_yr':'float', 'sector':'float', 'nssregion':'float', 'district':'float', 'stratum':'float', 'substratum':'float', 'subround':'float', 'fodsubregion':'float', 'houshold_nmbr':'float', 'hhmember_nmbr':'float', 'relationtohead':'float', 'sex':'float', 'age':'Int64', 'maritalstatus':'float', 'max_edu':'float', 'upa_code':'float', 'nic2008code':'float', 'informant_srlno':'float', 'informnt_sex':'float', 'dayofweek':'float', 'typeofday':'float', 'mbr_resp_code':'float', 'time_from':'str', 'time_to':'str', 'wthr_multactvty':'float', 'wthr_simltnactvty':'float', 'actvtycode':'float', 'wthr_majoractvty':'float', 'actvtylocation':'float', 'paidornot':'float', 'entrptype':'float', 'nsc':'Int64', 'mult':'Int64'}).astype({'fsu':'Int64', 'sch':'Int64', 'survey_yr':'Int64', 'sector':'Int64', 'nssregion':'Int64', 'district':'Int64', 'stratum':'Int64', 'substratum':'Int64', 'subround':'Int64', 'fodsubregion':'Int64', 'houshold_nmbr':'Int64', 'hhmember_nmbr':'Int64', 'relationtohead':'Int64', 'sex':'Int64', 'maritalstatus':'Int64', 'max_edu':'Int64', 'upa_code':'Int64', 'nic2008code':'Int64', 'informant_srlno':'Int64', 'informnt_sex':'Int64', 'dayofweek':'Int64', 'typeofday':'Int64', 'mbr_resp_code':'Int64', 'wthr_multactvty':'Int64', 'wthr_simltnactvty':'Int64', 'actvtycode':'Int64', 'wthr_majoractvty':'Int64', 'actvtylocation':'Int64', 'paidornot':'Int64', 'entrptype':'Int64'}).astype({'fsu':'str', 'sch':'str', 'survey_yr':'str', 'sector':'str', 'nssregion':'str', 'district':'str', 'stratum':'str', 'substratum':'str', 'subround':'str', 'fodsubregion':'str', 'houshold_nmbr':'str', 'hhmember_nmbr':'str', 'relationtohead':'str', 'sex':'str', 'maritalstatus':'str', 'max_edu':'str', 'upa_code':'str', 'nic2008code':'str', 'informant_srlno':'str', 'informnt_sex':'str', 'dayofweek':'str', 'typeofday':'str', 'mbr_resp_code':'str', 'wthr_multactvty':'str', 'wthr_simltnactvty':'str', 'actvtycode':'str', 'wthr_majoractvty':'str', 'actvtylocation':'str', 'paidornot':'str', 'entrptype':'str'})

#endregion

# Creating / modifying any relevant variables
#region
nppdata['huid'] = gen_huid(nppdata)

nppdata['puid'] = gen_puid(nppdata)

nppdata['nssregion'] = mod_nssregion(nppdata)

nppdata['fodsubregion'] = mod_fodsubregion(nppdata)
#endregion

# Making the dataframe wide from long and adding a custom duration column
#region
nppdata['helper'] = nppdata['puid'] + '-' + nppdata['time_from'] + '-' + nppdata['time_to']

nppdata['activity_idx'] = nppdata.groupby('helper').cumcount() + 1

nppdata['activity_idx'] = nppdata['activity_idx'].astype('Int64')

widenppdata = nppdata.loc[nppdata['activity_idx'].notna(), ['helper', 'activity_idx', 'actvtycode', 'wthr_majoractvty', 'actvtylocation', 'paidornot', 'entrptype']].pivot(
    index=['helper'],
    columns='activity_idx',
    values=['actvtycode', 'wthr_majoractvty', 'actvtylocation', 'paidornot', 'entrptype']
    )

widenppdata.columns = [f'{i}_{j}' for i, j in widenppdata.columns]

widenppdata = widenppdata.reset_index()

widenppdata = pd.merge(nppdata[['huid', 'puid', 'sch_id', 'fsu', 'sch', 'survey_yr', 'sector', 'nssregion', 'district', 'stratum', 'substratum', 'subround', 'fodsubregion', 'houshold_nmbr', 'hhmember_nmbr', 'relationtohead', 'sex', 'age', 'maritalstatus', 'max_edu', 'upa_code', 'nic2008code', 'informant_srlno', 'informnt_sex', 'dayofweek', 'typeofday', 'mbr_resp_code', 'time_from', 'time_to', 'wthr_multactvty', 'wthr_simltnactvty', 'nsc', 'mult', 'helper']].drop_duplicates(subset=['helper']), widenppdata, how='left', on='helper')

widenppdata['activity_duration'] = getduration(widenppdata)

#endregion

del nppdata

widenppdata = widenppdata[['huid', 'puid', 'sch_id', 'fsu', 'sch', 'survey_yr', 'sector', 'nssregion', 'district', 'stratum', 'substratum', 'subround', 'fodsubregion', 'houshold_nmbr', 'hhmember_nmbr', 'relationtohead', 'sex', 'age', 'maritalstatus', 'max_edu', 'upa_code', 'nic2008code', 'informant_srlno', 'informnt_sex', 'dayofweek', 'typeofday', 'mbr_resp_code', 'time_from', 'time_to', 'activity_duration', 'wthr_multactvty', 'wthr_simltnactvty', 'actvtycode_1', 'actvtycode_2', 'actvtycode_3', 'wthr_majoractvty_1', 'wthr_majoractvty_2', 'wthr_majoractvty_3', 'actvtylocation_1', 'actvtylocation_2', 'actvtylocation_3', 'paidornot_1', 'paidornot_2', 'paidornot_3', 'entrptype_1', 'entrptype_2', 'entrptype_3', 'nsc', 'mult']]

print("ฅ₍^•⩊ •マⳊ :: dataset 2/2 done")


# %%
# Code to export the dataframes and columndetails

try:
    os.mkdir(filelocation/'Processed TUS 2024 files')
    print('ฅ₍^•⩊ •マⳊ :: creating folder and saving files...')
    nhhdata.to_csv(filelocation/'Processed TUS 2024 files'/'householdleveldata.csv', index=False)
    widenppdata.to_csv(filelocation/'Processed TUS 2024 files'/'personleveldata.csv', index=False)
    print('ฅ₍^•⩊ •マⳊ :: all done!')
except PermissionError:
    print('ฅ₍^•⩊ •マⳊ :: permission denied by system to create folder to save files')
    sys.exit()
except Exception as e:
    print(f'ฅ₍^•⩊ •マⳊ :: an error occurred while saving output: {e}')
    sys.exit()



