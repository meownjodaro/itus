# **Harmonising TUS 2019 and TUS 2024**

To harmonise the two rounds of the Indian Time Use Survey, identify the variables that you want to merge and extract them into a singular dataset. This ensures a more straightforward harmonisation process given the variation in how data is stored between the two rounds. 

Variables are largely the same across both waves and have their names standardised by the provided scripts; what few differences remain are mentioned below. Some are relatively minor concerns, like knowing that households across both waves may share the same `huid`. Others require somewhat more effort, like recoding districts created between 2019 and 2024 back to the value of their 2019 ‘parent’ district to ensure consistency in district assignment. Take care of all such variables prior to merging the 2019 and 2024 datasets together.

<br>

* Variables with relatively minor issues. Be cognisant of them / make the necessary changes (e.g. adding a wave identifier) if they are required in the analysis  
  * `huid`: Different observations across both waves could share the same value  
  * `fsu`: No major issue but keep in mind these represent FSU values for two completely different waves  
  * `sch`: No major issue but keep in mind that these represent values for schedules from two different years  
  * `sch_id`: No major issue but keep in mind that these represent values for schedules from two different years  
  * `stratum`: No major issue but if your analysis requires this value it is recommended to review the sampling procedure documentation that came with the raw data  
  * `substratum`: No major issue but if your analysis requires this value it is recommended to review the sampling procedure documentation that came with the raw data  
  * `subround`: Values are the same but represent quarters from different years  
  * `primsrc_cookng`: The 2019 codebook—and the microdata portal—say that ‘Other’ fuel type is represented by both 9 and 19 but no values coded 9 are present in the data  
  * `maritalstatus`: The 2019 variable is slightly different, the value representing a married respondent says ‘Currently married & living together’ while the 2024 version of the same value is labelled ‘Currently married’

<br>

* Variables with issues where the user has to be somewhat more cognisant than usual  
  * `fodsubregion`: The 2019 variable contains both string / character and numeric values. Such values are missing from the 2024 variable, either indicating their absence or replacement with numeric values  
  * `landpossd`: The 2019 variable is in hectares while 2024 variable is in acres, conversion is not possible since the variable is a categorical variable

<br>

* Variables that were split in some manner and other variables related to said splits  
  * Expenditures  
    * `D_annuexpondurbls`: In the 2024 wave, an additional expense item called expenses on clothes, shoes, and similar items is added and ‘takes over’ item D. The 2024 version of this variable is instead called `E_annuexpondurbls`  
    * `D_annuexponcloth`: This variable is newly added in 2024 and no counterpart exists for it in 2019  
    * `A+B+C+D/12_mnthlyexp`: The 2024 version of the variable is called `A+B+C+(D+E/12)_mnthlyexp` and includes an additional expense item on clothing, shoes, and other similar items  
  * House  
    * `type_dwlng`: This variable representing ownership of dwelling (owned, rented, no dwelling, or other) is absent in 2019  
    * `type_strctrdwlng`: This variable represents quality of dwelling (kucha, semi-pucca, or pucca). The 2019 variable includes an additional variable to capture if the respondent has no dwelling while the 2024 version of the variable does not include this variable since `type_dwlng` captures it  
  * Childcare  
    * `any5yrplusneedbutnospzcare`: This variable from 2019 capturing both the presence of a child with special care needs and the absence of said care has no direct counterpart in 2024; instead being split into two different variables, `any5yrplusneedspzcare` (representing if there is a child with special care needs) and `5yrplusspzcareavlbl` (if said care is available for the aforementioned child)

<br>

* Variables entirely absent in one of the waves  
  * `level`: Absent from 2024 since there are only two files  
  * `informnt_sex`: Absent in 2019  
  * `relationtoinformnt`: Absent in 2024

<br>

* Variables that require effort to harmonise or cannot be harmonised  
  * `district`: There are a number of differences caused by new districts being created. Use the attached CSV files—*tus2019districts\_toharmonise.csv* and *tus2024districts\_toharmonise.csv*—to harmonise this variable. To do this  
    * Within your dataset create a temporary variable called `dcode` made up of first two digits of `nssregion` (converted to integer datatype and then string / character) and joined with the `district` variable using a simple dash e.g. 11-1  
    * Find matching `dcode` values from the dataset in the CSV  
    * Replace the `district` value in the dataset with the value in the CSV  
  * `state`: This variable is not present in the data but can be created from the first two digits of `nssregion`. Only select values need to be harmonised for the 2024 wave with the help of *tus2024states\_toharmonise.csv*. To do this  
    * Within your dataset create a temporary variable called `dcode` made up of first two digits of `nssregion` (converted to integer datatype and then string / character) and joined with the `district` variable using a simple dash e.g. 11-1  
    * Find matching `dcode` values from the dataset in the CSV  
    * Replace the `state` value in the dataset with the value in the CSV  
  * `state_name`: To ensure values for these are harmonised across waves, first create and harmonise the `state` variable. Then use the 2019 state name CSV to merge in state names for both 2019 and 2024  
  * `district_name`: To ensure values for these are harmonised across waves, first harmonise the `district` variable. Then use the 2019 district name CSV to merge in district names for both 2019 and 2024  
  * `informant_srlno`: The 2019 variable is present in Level 1 (at the household level) while in 2024 it is present in all files, the household level data and person level data. Additionally in 2024, the person level variant of the variable is found to contain different values for the same household implying different individuals may have provided information on different family members; a distinction we cannot make for 2019
