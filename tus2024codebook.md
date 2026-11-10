\[Original\] \= variable from the dataset with no or minimal changes, \[Modified\] \= variable that was slightly modified or changed in how it is presented, \[Created\] \= variable that was created and is not present in the original dataset

# **Household-level data**

| Variable name | Description | Value labels | Value descriptions |
| :---- | :---- | :---- | :---- |
| huid | \[Created\] A 7-digit unique ID for each household surveyed | – | – |
| sch\_id | \[Original\] Schedule ID | – | – |
| fsu | \[Original\] First Stage Sampling (FSU) the observation belongs to; each unique value is 5-digits long | – | – |
| sch | \[Original\] Schedule | – | – |
| survey\_yr | \[Original\] Year the survey was conducted | – | – |
| sector | \[Original\] Whether the region was rural or urban | 1 | Rural |
|  |  | 2 | Urban |
| nssregion | \[Original\] A 3-digit code for NSS regions. First 2 digits represent state and last one represents sub-region in state; search for NSS Regions to find documentation or refer to PDFs included alongside the data to know the codes for the states. WARNING: Some software may read the variable as numeric-type instead of character-type because of which leading zeros may disappear (e.g. 071 \> 71\) and the values become 2-digits long instead of being 3-digits long | – | – |
| district | \[Original\] Code for districts. NOTE: Codes reused / restart for every new state e.g. dist A of state A & dist B of state B may both be coded as 1 | – | – |
| stratum | \[Original\] Strata as per survey design. Similar to the district variable, values are reused for each nssregion e.g. nssregion 351 and 281 can both have a strata called 1 | – | – |
| substratum | \[Original\] Substratas as per survey design. Similar to the district variable, values are reused for each stratum. e.g. stratum 1 and stratum 2 can both have a substratum called 1 | – | – |
| subround | \[Original\] Period of the year the survey was conducted in, essentially which quarter of the year it was conducted in | 1 | January – March 2024 |
|  |  | 2 | April – June 2024 |
|  |  | 3 | July – September 2024 |
|  |  | 4 | October – December 2024 |
| fodsubregion | \[Original\] NSS field operations division sub-region. WARNING: Some software may read parts of the variable as numeric-type instead of character-type because of which leading zeros may disappear (e.g. 0822 \> 822\) and the values become 3-digits long instead of being 4-digits long | – | – |
| houshold\_nmbr | \[Original\] Serial number of the household surveyed in a given FSU. Since max 14 were surveyed per FSU this ranges from 1 to 14 | – | – |
| informant\_srlno | \[Original\] Roster number of the informant from the household roster. NOTE:  Similar to variables like household\_nmbr it is not unique to each observation. Contains out-of-bound values (e.g. 0, 990\) that may have specific denotation | – | – |
| infmnt\_resp\_code | \[Original\] Informant response code. Condition / behaviour of the survey respondent with regards to the survey | 1 | Informant was co-operative and capable |
|  |  | 2 | Informant was co-operative but not capable |
|  |  | 3 | Informant was busy |
|  |  | 4 | Informant was reluctant |
|  |  | 9 | Other response |
| srvy\_code | \[Original\] Survey code. If the surveyed household was the intended household or not | 1 | Household surveyed: Original |
|  |  | 2 | Household surveyed: Replacement |
|  |  | 3 | Household surveyed: Casualty |
| sub\_casualtycode | \[Original\] Substitution or Casualty code. If the intended household was not surveyed, then the reason for it. NOTE: If intended household was surveyed then this value should be empty | 1 | Informant was busy |
|  |  | 2 | Members were away from home |
|  |  | 3 | Informant was non-cooperative |
|  |  | 9 | Other |
| dateofsurvey | \[Original\] Date on which the survey was conducted in numeric DD-MM-YYYY format without any separators. NOTE: There is some ambiguity as to whether this represents the date of interview for the time use schedule. Cross-verifying it by extracting day of week from this and comparing it against the day of week recorded as per the time use schedule does show a \>90% match, lending some credibility to the fact that this might represent date of interview. WARNING: Some software may auto-interpret this variable as dates and change the display format | – | – |
| hhsize | \[Original\] Size of the household | – | – |
| relig | \[Original\] Religious affiliation of the household | 1 | Hinduism |
|  |  | 2 | Islam |
|  |  | 3 | Christianity |
|  |  | 4 | Sikhism |
|  |  | 5 | Jainism |
|  |  | 6 | Buddhism |
|  |  | 7 | Zoroastrianism |
|  |  | 9 | Others |
| castegrp | \[Original\] Caste or social group affiliation of the household | 1 | Scheduled Tribe |
|  |  | 2 | Scheduled Caste |
|  |  | 3 | Other Backward Class |
|  |  | 9 | Others |
| landpossd | \[Original\] Land possessed by the household at time of survey in acres. Contains out-of-bound values (e.g. 99\) that may have specific denotation | 1 | Less than 0.01 acres |
|  |  | 2 | 0.01 \- 0.05 acres |
|  |  | 3 | 0.05 \- 0.5 acres |
|  |  | 4 | 0.5 \- 1.0 acres |
|  |  | 5 | 1.0 \- 2.5 acres |
|  |  | 6 | 2.5 \- 5.0 acres |
|  |  | 7 | 5.0 \- 7.5 acres |
|  |  | 8 | 7.5 \- 10.0 acres |
|  |  | 10 | 10.0 \- 15.0 acres |
|  |  | 11 | 15.0 \- 20.0 acres |
|  |  | 12 | Equal to or more than 20.0 acres |
| A\_usualmnexp | \[Original\] Usual consumer expenditure in a month for household purposes out of purchase – A | – | – |
| B\_impvalmnhomstck | \[Original\] Imputed value of usual consumption in a month from home grown stock – B | – | – |
| C\_impvalmninknd | \[Original\] Imputed value of usual consumption in a month from wages in kind, free collection, gifts, etc – C | – | – |
| D\_annuexponcloth | \[Original\] Expenditure on purchase of items like clothing, footwear etc. during the last 365 days – D. NOTE: Designation of item D changed from durables in 2019 data to clothes in 2024 i.e this data | – | – |
| E\_annuexpondurbls | \[Original\] Expenditure on purchase of household durables during last 365 days – D. NOTE: This is a new item added to house durable goods exp which was moved from item d in 2019 data to item e in 2025 i.e this data | – | – |
| A+B+C+(D+E/12)\_mnthlyexp | \[Original\] Usual monthly consumer expenditure: \[a+b+c+(d+6/12)\]. NOTE: For 2024 i.e this data monthly exp may increase due to addition of clothes exp so refer to survey documentation of 2019 to see if clothes exp was captured in existing item blocks or not | – | – |
| primsrc\_cookng | \[Original\] Primary source of energy for cooking | 1 | Firewood, chips, & crop residue |
|  |  | 2 | LPG |
|  |  | 3 | Other natural gas |
|  |  | 4 | Dung cake |
|  |  | 5 | Kerosene |
|  |  | 6 | Coke / coal |
|  |  | 7 | Gobar gas |
|  |  | 8 | Other biogas |
|  |  | 10 | Charcoal |
|  |  | 11 | Electricity (incl. generated by solar / wind power generators) |
|  |  | 12 | No cooking arrangement |
|  |  | 19 | Others |
| primsrc\_lgtng | \[Original\] Primary source of energy for lighting | 1 | Electricity (incl. generated by solar / wind power generators) |
|  |  | 2 | Kerosene |
|  |  | 3 | Other oil |
|  |  | 4 | Gas |
|  |  | 5 | Candle |
|  |  | 6 | No lighting arrangement |
|  |  | 9 | Others |
| type\_washgfclth | \[Original\] Type of washing of clothes | 1 | Mechanical by household members |
|  |  | 2 | Manual by household members |
|  |  | 3 | By outsourcing |
| type\_swpngfflr | \[Original\] Type of sweeping of floor | 1 | Mechanical by household members |
|  |  | 2 | Manual by household members |
|  |  | 3 | By outsourcing |
| type\_dwlng | \[Original\] Whether those being interviewed live in an owned, rented, or no dwelling | 1 | Owned |
|  |  | 2 | Rented |
|  |  | 3 | No dwelling unit |
|  |  | 9 | Others |
| type\_strctrdwlng | \[Original\] Type of structure of the dwelling unit if dwelling is owned, rented, or other | 1 | Kutcha |
|  |  | 2 | Semi-pucca |
|  |  | 3 | Pucca |
| any5yrplusneedspzcare | \[Original\] If there is a 5 (or 5+) year old who needs special care. NOTE: This splits and partly changes the 2019 equivalent variable \<if there is member of age 5 years and above needing special care but no care giver is available\> | 1 | Yes |
|  |  | 2 | No |
| 5yrplusspzcareavlbl | \[Original\] Is there any caregiver available among the household members for caring for the 5 (or 5+) year old with special care needs—if ‘Yes’ to any5yrplusneedspzcare. NOTE: This splits and partly changes the 2019 equivalent variable \<if there is member of age 5 years and above needing special care but no care giver is available\> | 1 | Yes |
|  |  | 2 | No |
|  |  |  |  |
| canvasstime | \[Original\] Time (in minutes) it took to canvass | – | – |
| nsc | \[Original\] NSC | – | – |
| mult | \[Original\] Multiplier used to help generate estimates like state-wise averages | – | – |
<br>
<br>
# **Person-level data**

| Variable name | Description | Value labels | Value descriptions |
| :---- | :---- | :---- | :---- |
| huid | \[Created\] A seven-digit unique ID for each household surveyed | – | – |
| puid | \[Created\] A 9-digit unique ID for each household member on whom data was collected | – | – |
| sch\_id | \[Original\] Schedule ID | – | – |
| fsu | \[Original\] First Stage Sampling (FSU) the observation belongs to; each unique value is 5-digits long | – | – |
| sch | \[Original\] Schedule | – | – |
| survey\_yr | \[Original\] Year the survey was conducted | – | – |
| sector | \[Original\] Whether the region was rural or urban | 1 | Rural |
|  |  | 2 | Urban |
| nssregion | \[Original\] A 3-digit code for NSS regions. First 2 digits represent state and last one represents sub-region in state; search for NSS Regions to find documentation or refer to PDFs included alongside the data to know the codes for the states. WARNING: Some software may read the variable as numeric-type instead of character-type because of which leading zeros may disappear (e.g. 071 \> 71\) and the values become 2-digits long instead of being 3-digits long | – | – |
| district | \[Original\] Code for districts. NOTE: Codes reused / restart for every new state e.g. dist A of state A & dist B of state B may both be coded as 1 | – | – |
| stratum | \[Original\] Strata as per survey design. Similar to the district variable, values are reused for each nssregion e.g. nssregion 71 and 301 can both have a strata called 1 | – | – |
| substratum | \[Original\] Substratas as per survey design. Similar to the district variable, values are reused for each stratum. e.g. stratum 1 and stratum 2 can both have a substratum called 1 | – | – |
| subround | \[Original\] Period of the year the survey was conducted in, essentially which quarter of the year it was conducted in | 1 | January – March 2024 |
|  |  | 2 | April – June 2024 |
|  |  | 3 | July – September 2024 |
|  |  | 4 | October – December 2024 |
| fodsubregion | \[Original\] NSS field operations division sub-region. WARNING: Some software may read parts of the variable as numeric-type instead of character-type because of which leading zeros may disappear (e.g. 0822 \> 822\) and the values become 3-digits long instead of being 4-digits long | – | – |
| houshold\_nmbr | \[Original\] Serial number of the household surveyed in a given FSU. Since max 14 were surveyed per FSU this ranges from 1 to 14 | – | – |
| hhmember\_nmbr | \[Original\] Roster number or serial number of a person from the household roster. Goes upto 2-digits and similar to household number is not unique to each observation | – | – |
| relationtohead | \[Original\] Relation of the household member to the household head | 1 | Self i.e. is the household head |
|  |  | 2 | Spouse of head |
|  |  | 3 | Child (who is married) of head |
|  |  | 4 | Spouse of child (who is married) of head |
|  |  | 5 | Child (unmarried) of head |
|  |  | 6 | Grandchild of head |
|  |  | 7 | Father / mother / father-in-law / mother-in-law of head |
|  |  | 8 | Brother / sister / brother-in-law /  sister-in-law / other relatives of head |
|  |  | 9 | Servants / employees / other non-relatives of head |
| sex | \[Original\] Sex of household member | 1 | Male |
|  |  | 2 | Female |
|  |  | 3 | Transgender |
| age | \[Original\] Age of household member | – | – |
| maritalstatus | \[Original\] Marital status of household member | 1 | Never married |
|  |  | 2 | Currently married |
|  |  | 3 | Widowed |
|  |  | 4 | Divorced / separated |
| max\_edu | \[Original\] Highest educational status achieved by household member | 1 | Not literate |
|  |  | 2 | Literate (below primary education) |
|  |  | 3 | Primary education |
|  |  | 4 | Upper primary / middle education |
|  |  | 5 | Secondary education |
|  |  | 6 | Higher secondary education |
|  |  | 7 | Diploma / certificate course (up to secondary education) |
|  |  | 8 | Diploma / certificate course (higher secondary education) |
|  |  | 10 | Diploma / certificate course (graduation & above). NOTE: No value 9 exists in data or questionnaire provided in report |
|  |  | 11 | Graduate |
|  |  | 12 | Post-graduate & above |
| upa\_code | \[Original\] Usual principal activity status of the household member  | 11 | Worked in household enterprise (self-employed): own account worker |
|  |  | 12 | Worked in household enterprise (self-employed): employer |
|  |  | 21 | Worked as helper in household enterprise (unpaid family worker) |
|  |  | 31 | Worked as regular salaried/ wage employee |
|  |  | 41 | Worked as casual wage labour: in public works |
|  |  | 51 | Worked as casual wage labour: in other types of work |
|  |  | 81 | Did not work but was seeking and/or available for work |
|  |  | 91 | Attended educational institution |
|  |  | 92 | Attended domestic duties only |
|  |  | 93 | Attended domestic duties and was also engaged in free collection of goods (vegetables, roots, firewood, cattle feed, etc.), sewing, tailoring, weaving, etc. for household use |
|  |  | 94 | Rentiers, pensioners , remittance recipients, etc |
|  |  | 95 | Not able to work due to disability |
|  |  | 97 | Others (including begging, prostitution, etc.) |
| nic2008code | \[Original\] Division-level National Industrial Classification (NIC) 2008 codes (excluding 98\) | – | – |
| informant\_srlno | \[Original\] Roster number of the informant from the household roster. NOTE:  Similar to variables like household\_nmbr it is not unique to each observation. Contains out-of-bound values (e.g. 990\) that may have specific denotation | – | – |
| informnt\_sex | \[Original\] Sex of the informant. NOTE: This variable was not present in 2019 data | 1 | Male |
|  |  | 2 | Female |
|  |  | 3 | Transgender |
| dayofweek | \[Original\] Day of the week for which time use data was collected | 1 | Monday |
|  |  | 2 | Tuesday |
|  |  | 3 | Wednesday |
|  |  | 4 | Thursday |
|  |  | 5 | Friday |
|  |  | 6 | Saturday |
|  |  | 7 | Sunday |
| typeofday | \[Original\] Type of day. This represents whether the day was a typical day for the person, the definition changes depending on who the person is for e.g. a typical day for an employed person would be where they are working. Please refer to TUS report for more information | 1 | Normal day |
|  |  | 2 | Other day |
| mbr\_resp\_code | \[Original\] Response code for member, whether co-operative or not | 1 | Co-operative |
|  |  | 2 | Non-cooperative |
| time\_from | \[Original\] Start time of a time slot | – | – |
| time\_to | \[Original\] End time of a time slot | – | – |
| activity\_duration | \[Created\] Duration of the corresponding time slot in minutes, is in multiples of 30 | – | – |
| wthr\_multactvty | \[Original\] Whether or not multiple activities were performed in this time slot (as per TUS guidelines at least 10 mins had to be spent to qualify, no more than three activities can be recorded per slot) | 1 | Yes |
|  |  | 2 | No |
| wthr\_simltnactvty | \[Original\] Assuming multiple activities were performed in the time slot, were they performed simultaneously? | 1 | Yes |
|  |  | 2 | No |
| actvtycode\_1 | \[Modified\] Activity code as per the International Classification of Activities for Time Use Statistics 2016 (ICATUS 2016); NOTE: Since this resource changes the unit of observation of the data, all activity-related data from here on out have three columns to record data on each of the three possible activities that can be recorded per time slot | – | – |
| actvtycode\_2 | \[Modified\] Activity code as per the International Classification of Activities for Time Use Statistics 2016 (ICATUS 2016\) | – | – |
| actvtycode\_3 | \[Modified\] Activity code as per the International Classification of Activities for Time Use Statistics 2016 (ICATUS 2016\) | – | – |
| wthr\_majoractvty\_1 | \[Modified\] If multiple activities were performed, whether the activity recorded in actvtycode\_1 was the major activity | 1 | Major |
|  |  | 2 | Minor |
| wthr\_majoractvty\_2 | \[Modified\] If multiple activities were performed, whether the activity recorded in actvtycode\_2 was the major activity | 1 | Major |
|  |  | 2 | Minor |
| wthr\_majoractvty\_3 | \[Modified\] If multiple activities were performed, whether the activity recorded in actvtycode\_3 was the major activity | 1 | Major |
|  |  | 2 | Minor |
| actvtylocation\_1 | \[Modified\] For the activity recorded in actvtycode\_1, where the activity was performed | 1 | Within premises of the dwelling unit of the selected household |
|  |  | 2 | Outside premises of the dwelling unit of the selected household in fixed location |
|  |  | 3 | Outside premises of the dwelling unit of the selected household in non-fixed location |
| actvtylocation\_2 | \[Modified\] For the activity recorded in actvtycode\_2, where the activity was performed | 1 | Within premises of the dwelling unit of the selected household |
|  |  | 2 | Outside premises of the dwelling unit of the selected household in fixed location |
|  |  | 3 | Outside premises of the dwelling unit of the selected household in non-fixed location |
| actvtylocation\_3 | \[Modified\] For the activity recorded in actvtycode\_3, where the activity was performed | 1 | Within premises of the dwelling unit of the selected household |
|  |  | 2 | Outside premises of the dwelling unit of the selected household in fixed location |
|  |  | 3 | Outside premises of the dwelling unit of the selected household in non-fixed location |
| paidornot\_1 | \[Modified\] For the activity recorded in actvtycode\_1, if it was paid or unpaid  | 1 | Not for payment: self development/ self care/ self maintenance, etc. |
|  |  | 2 | Not for payment: care for children, sick, elderly, differently-abled persons in own households |
|  |  | 3 | Not for payment: production of other services (except care activities as covered in code 02\) for own consumption |
|  |  | 4 | Not for payment: production of goods for own consumption |
|  |  | 5 | Not for payment: voluntary work for production of goods in households |
|  |  | 6 | Not for payment: voluntary work for production of services in households |
|  |  | 7 | Not for payment: voluntary work for production of goods in market / non-market units |
|  |  | 8 | Not for payment: voluntary work for production of services in market / non-market units |
|  |  | 9 | Not for payment: unpaid trainee work for production of goods |
|  |  | 10 | Not for payment: unpaid trainee work for production of services |
|  |  | 11 | Not for payment: other unpaid work for production of goods |
|  |  | 12 | Not for payment: other unpaid work for production of services |
|  |  | 13 | For payment: self-employment: for production of goods |
|  |  | 14 | For payment: self-employment: for production of services |
|  |  | 15 | For payment: regular wage / salary: for production of goods |
|  |  | 16 | For payment: regular wage / salary: for production of services |
|  |  | 17 | For payment: casual labour: for production of goods |
|  |  | 18 | For payment: casual labour: for production of services |
| paidornot\_2 | \[Modified\] For the activity recorded in actvtycode\_2, if it was paid or unpaid  | 1 | Not for payment: self development/ self care/ self maintenance, etc. |
|  |  | 2 | Not for payment: care for children, sick, elderly, differently-abled persons in own households |
|  |  | 3 | Not for payment: production of other services (except care activities as covered in code 02\) for own consumption |
|  |  | 4 | Not for payment: production of goods for own consumption |
|  |  | 5 | Not for payment: voluntary work for production of goods in households |
|  |  | 6 | Not for payment: voluntary work for production of services in households |
|  |  | 7 | Not for payment: voluntary work for production of goods in market / non-market units |
|  |  | 8 | Not for payment: voluntary work for production of services in market / non-market units |
|  |  | 9 | Not for payment: unpaid trainee work for production of goods |
|  |  | 10 | Not for payment: unpaid trainee work for production of services |
|  |  | 11 | Not for payment: other unpaid work for production of goods |
|  |  | 12 | Not for payment: other unpaid work for production of services |
|  |  | 13 | For payment: self-employment: for production of goods |
|  |  | 14 | For payment: self-employment: for production of services |
|  |  | 15 | For payment: regular wage / salary: for production of goods |
|  |  | 16 | For payment: regular wage / salary: for production of services |
|  |  | 17 | For payment: casual labour: for production of goods |
|  |  | 18 | For payment: casual labour: for production of services |
| paidornot\_3 | \[Modified\] For the activity recorded in actvtycode\_3, if it was paid or unpaid  | 1 | Not for payment: self development/ self care/ self maintenance, etc. |
|  |  | 2 | Not for payment: care for children, sick, elderly, differently-abled persons in own households |
|  |  | 3 | Not for payment: production of other services (except care activities as covered in code 02\) for own consumption |
|  |  | 4 | Not for payment: production of goods for own consumption |
|  |  | 5 | Not for payment: voluntary work for production of goods in households |
|  |  | 6 | Not for payment: voluntary work for production of services in households |
|  |  | 7 | Not for payment: voluntary work for production of goods in market / non-market units |
|  |  | 8 | Not for payment: voluntary work for production of services in market / non-market units |
|  |  | 9 | Not for payment: unpaid trainee work for production of goods |
|  |  | 10 | Not for payment: unpaid trainee work for production of services |
|  |  | 11 | Not for payment: other unpaid work for production of goods |
|  |  | 12 | Not for payment: other unpaid work for production of services |
|  |  | 13 | For payment: self-employment: for production of goods |
|  |  | 14 | For payment: self-employment: for production of services |
|  |  | 15 | For payment: regular wage / salary: for production of goods |
|  |  | 16 | For payment: regular wage / salary: for production of services |
|  |  | 17 | For payment: casual labour: for production of goods |
|  |  | 18 | For payment: casual labour: for production of services |
| entrptype\_1 | \[Modified\] For the activity recorded in actvtycode\_1, if done for codes 07 though 18 in paidornot\_1, then what kind of enterprise it was done for | 1 | Proprietary |
|  |  | 2 | Partnership |
|  |  | 3 | Government / local body |
|  |  | 4 | Autonomous bodies |
|  |  | 5 | Public / private limited company |
|  |  | 6 | Cooperative societies |
|  |  | 7 | Trust / other non-profit institutions |
|  |  | 8 | Employer’s households (i.e., private households employing maidservants, watchmen, cooks etc.) |
|  |  | 9 | Other |
| entrptype\_2 | \[Modified\] For the activity recorded in actvtycode\_2, if done for codes 07 though 18 in paidornot\_2, then what kind of enterprise it was done for | 1 | Proprietary |
|  |  | 2 | Partnership |
|  |  | 3 | Government / local body |
|  |  | 4 | Autonomous bodies |
|  |  | 5 | Public / private limited company |
|  |  | 6 | Cooperative societies |
|  |  | 7 | Trust / other non-profit institutions |
|  |  | 8 | Employer’s households (i.e., private households employing maidservants, watchmen, cooks etc.) |
|  |  | 9 | Other |
| entrptype\_3 | \[Modified\] For the activity recorded in actvtycode\_3, if done for codes 07 though 18 in paidornot\_3, then what kind of enterprise it was done for | 1 | Proprietary |
|  |  | 2 | Partnership |
|  |  | 3 | Government / local body |
|  |  | 4 | Autonomous bodies |
|  |  | 5 | Public / private limited company |
|  |  | 6 | Cooperative societies |
|  |  | 7 | Trust / other non-profit institutions |
|  |  | 8 | Employer’s households (i.e., private households employing maidservants, watchmen, cooks etc.) |
|  |  | 9 | Other |
| nsc | \[Original\] NSC | – | – |
| mult | \[Original\] Multiplier used to help generate estimates like state-wise averages | – | – |

