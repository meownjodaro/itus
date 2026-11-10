\[Original\] \= variable from the dataset with no or minimal changes, \[Modified\] \= variable that was slightly modified or changed in how it is presented, \[Created\] \= variable that was created and is not present in the original dataset

# **Level 1 (household level)**

| Variable name | Description | Value labels | Value descriptions |
| :---- | :---- | :---- | :---- |
| huid | \[Created\] A 7-digit unique ID for each household surveyed | – | – |
| sch\_id | \[Original\] Schedule ID | – | – |
| fsu | \[Original\] First Stage Sampling (FSU) the observation belongs to; each value is 5-digits long | – | – |
| sch | \[Original\] Schedule | – | – |
| survey\_yr | \[Original\] Year the survey was conducted | – | – |
| sector | \[Original\] Whether the region was rural or urban | 1 | Rural |
|  |  | 2 | Urban |
| nssregion | \[Original\] A 3-digit code for NSS regions. First 2 digits represent state and last one represents sub-region in state; search for NSS Regions to find documentation or refer to PDFs included alongside OpenCity data to know the codes for the states. WARNING: Some software may read the variable as numeric-type instead of character-type because of which leading zeros may disappear (e.g. 071 \> 71\) and the values become 2-digits long instead of being 3-digits long | – | – |
| district | \[Original\] Code for districts. NOTE: Codes reused / restart for every new state e.g. dist A of state A & dist B of state B may both be coded as 1 | – | – |
| stratum | \[Original\] Strata as per survey design. Similar to the district variable, values are reused for each nssregion e.g. nssregion 351 and 281 can both have a strata called 1\. Contains out-of-bound values (e.g. 99\) that may have specific denotation | – | – |
| substratum | \[Original\] Substratas as per survey design. Similar to the district variable, values are reused for each stratum. e.g. stratum 1 and stratum 2 can both have a substratum called 1 | – | – |
| subround | \[Original\] Period of the year the survey was conducted in, essentially which quarter of the year it was conducted in | 1 | January – March 2019 |
|  |  | 2 | April – June 2019 |
|  |  | 3 | July – September 2019 |
|  |  | 4 | October – December 2019 |
| fodsubregion | \[Original\] NSS field operations division sub-region. WARNING: For 2019, this contains both numeric and string codes e.g. MIZ and 0822\. Also some software may read parts of the variable as numeric-type instead of character-type because of which leading zeros may disappear (e.g. 0822 \> 822\) and the values become 3-digits long instead of being 4-digits long | – | – |
| houshold\_nmbr | \[Original\] Serial number of the household surveyed in a given FSU. Since max 14 were surveyed per FSU this ranges from 1 to 14 | – | – |
| level | \[Original\] Level of data, in this case 1 | – | – |
| informant\_srlno | \[Original\] Roster number of the informant from the household roster. NOTE:  Similar to variables like household\_nmbr it is not unique to each observation. Contains out-of-bound values (e.g. 99\) that may have specific denotation | – | – |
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
| dateofsurvey | \[Original\] Date on which the survey was conducted in numeric DDMMYY format without any separators. NOTE: There is some ambiguity as to whether this represents the date of interview for the time use schedule. Cross-verifying it by extracting day of week from this and comparing it against the day of week recorded as per the time use schedule does show a \>90% match, lending some credibility to the fact that this might represent date of interview. WARNING: Since there are no separators used, some software may read this as numeric values and remove leading zero from some dates making them 5-digits long instead of 6-digits long | – | – |
| dateofdispatch | \[Original\] Date on which the survey was dispatched in numeric DDMMYY format without any separators. WARNING: Since there are no separators used, some software may read this as numeric values and remove leading zero from some dates making them 5-digits long instead of 6-digits long | – | – |
| canvasstime | \[Original\] Time (in minutes) it took to canvass | – | – |
| noofinvestigators | \[Original\] No. of investigators in the team | – | – |
| rmrksinblock7 | \[Original\] Surveyor remarks from block 7 of the questionnaire | – | – |
| rmrksinblock8 | \[Original\] Surveyor remarks from block 8 of the questionnaire | – | – |
| rmrkselsewhere | \[Original\] Surveyor remarks from elsewhere in the questionnaire | – | – |
| rmrkselsewhere2 | \[Original\] Additional surveyor remarks from elsewhere in the questionnaire | – | – |
| nsc | \[Original\] NSC | – | – |
| mult | \[Original\] Multiplier used to help generate estimates like state-wise averages | – | – |
<br>
<br>
# **Level 2 (person level)**

| Variable name | Description | Value labels | Value descriptions |
| :---- | :---- | :---- | :---- |
| huid | \[Created\] A 7-digit unique ID for each household surveyed | – | – |
| puid | \[Created\] A 9-digit unique ID for each household member on whom data was collected | – | – |
| sch\_id | \[Original\] Schedule ID | – | – |
| fsu | \[Original\] First Stage Sampling (FSU) the observation belongs to; each value is 5-digits long | – | – |
| sch | \[Original\] Schedule | – | – |
| survey\_yr | \[Original\] Year the survey was conducted | – | – |
| sector | \[Original\] Whether the region was rural or urban | 1 | Rural |
|  |  | 2 | Urban |
| nssregion | \[Original\] A 3-digit code for NSS regions. First 2 digits represent state and last one represents sub-region in state; search for NSS Regions to find documentation or refer to PDFs included alongside OpenCity data to know the codes for the states. WARNING: Some software may read the variable as numeric-type instead of character-type because of which leading zeros may disappear (e.g. 071 \> 71\) and the values become 2-digits long instead of being 3-digits long | – | – |
| district | \[Original\] Code for districts. NOTE: Codes reused / restart for every new state e.g. dist A of state A & dist B of state B may both be coded as 1 | – | – |
| stratum | \[Original\] Strata as per survey design. Similar to the district variable, values are reused for each nssregion e.g. nssregion 351 and 281 can both have a strata called 1\. Contains out-of-bound values (e.g. 99\) that may have specific denotation | – | – |
| substratum | \[Original\] Substratas as per survey design. Similar to the district variable, values are reused for each stratum. e.g. stratum 1 and stratum 2 can both have a substratum called 1 | – | – |
| subround | \[Original\] Period of the year the survey was conducted in, essentially which quarter of the year it was conducted in | 1 | January – March 2019 |
|  |  | 2 | April – June 2019 |
|  |  | 3 | July – September 2019 |
|  |  | 4 | October – December 2019 |
| fodsubregion | \[Original\] NSS field operations division sub-region. WARNING: For 2019, this contains both numeric and string codes e.g. MIZ and 0822\. Also some software may read parts of the variable as numeric-type instead of character-type because of which leading zeros may disappear (e.g. 0822 \> 822\) and the values become 3-digits long instead of being 4-digits long | – | – |
| houshold\_nmbr | \[Original\] Serial number of the household surveyed in a given FSU. Since max 14 were surveyed per FSU this ranges from 1 to 14 | – | – |
| level | \[Original\] Level of data, in this case 2 | – | – |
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
|  |  | 2 | Currently married & living together |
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
| nsc | \[Original\] NSC | – | – |
| mult | \[Original\] Multiplier used to help generate estimates like state-wise averages | – | – |
<br>
<br>
# **Level 3 (household level)**

| Variable name | Description | Value labels | Value descriptions |
| :---- | :---- | :---- | :---- |
| huid | \[Created\] A 7-digit unique ID for each household surveyed | – | – |
| sch\_id | \[Original\] Schedule ID | – | – |
| fsu | \[Original\] First Stage Sampling (FSU) the observation belongs to; each value is 5-digits long | – | – |
| sch | \[Original\] Schedule | – | – |
| survey\_yr | \[Original\] Year the survey was conducted | – | – |
| sector | \[Original\] Whether the region was rural or urban | 1 | Rural |
|  |  | 2 | Urban |
| nssregion | \[Original\] A 3-digit code for NSS regions. First 2 digits represent state and last one represents sub-region in state; search for NSS Regions to find documentation or refer to PDFs included alongside OpenCity data to know the codes for the states. WARNING: Some software may read the variable as numeric-type instead of character-type because of which leading zeros may disappear (e.g. 071 \> 71\) and the values become 2-digits long instead of being 3-digits long | – | – |
| district | \[Original\] Code for districts. NOTE: Codes reused / restart for every new state e.g. dist A of state A & dist B of state B may both be coded as 1 | – | – |
| stratum | \[Original\] Strata as per survey design. Similar to the district variable, values are reused for each nssregion e.g. nssregion 351 and 281 can both have a strata called 1\. Contains out-of-bound values (e.g. 99\) that may have specific denotation | – | – |
| substratum | \[Original\] Substratas as per survey design. Similar to the district variable, values are reused for each stratum. e.g. stratum 1 and stratum 2 can both have a substratum called 1 | – | – |
| subround | \[Original\] Period of the year the survey was conducted in, essentially which quarter of the year it was conducted in | 1 | January – March 2019 |
|  |  | 2 | April – June 2019 |
|  |  | 3 | July – September 2019 |
|  |  | 4 | October – December 2019 |
| fodsubregion | \[Original\] NSS field operations division sub-region. WARNING: For 2019, this contains both numeric and string codes e.g. MIZ and 0822\. Also some software may read parts of the variable as numeric-type instead of character-type because of which leading zeros may disappear (e.g. 0822 \> 822\) and the values become 3-digits long instead of being 4-digits long | – | – |
| houshold\_nmbr | \[Original\] Serial number of the household surveyed in a given FSU. Since max 14 were surveyed per FSU this ranges from 1 to 14 | – | – |
| level | \[Original\] Level of data, in this case 3 | – | – |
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
| landpossd | \[Original\] Land possessed by the household at time of survey in hectares. Contains out-of-bound values (e.g. 99\) that may have specific denotation | 1 | Less than 0.005 hectares |
|  |  | 2 | 0.005 \- 0.02 hectares |
|  |  | 3 | 0.02 \- 0.21 hectares |
|  |  | 4 | 0.21 \- 0.41 hectares |
|  |  | 5 | 0.41 \- 1.01 hectares |
|  |  | 6 | 1.01 \- 2.01 hectares |
|  |  | 7 | 2.01 – 3.01 hectares |
|  |  | 8 | 3.01 \- 4.01 hectares |
|  |  | 10 | 4.01 \- 6.01 hectares |
|  |  | 11 | 6.01 \- 8.01 hectares |
|  |  | 12 | Equal to or more than 8.01 hectares |
| A\_usualmnexp | \[Original\] Usual consumer expenditure in a month for household purposes out of purchase – A | – | – |
| B\_impvalmnhomstck | \[Original\] Imputed value of usual consumption in a month from home grown stock – B | – | – |
| C\_impvalmninknd | \[Original\] Imputed value of usual consumption in a month from wages in kind, free collection, gifts, etc – C | – | – |
| D\_annuexpondurbls | \[Original\] Expenditure on purchase of household durable during last 365 days – D | – | – |
| A+B+C+D/12\_mnthlyexp | \[Original\] Usual monthly consumer expenditure: \[A+B+C+(D/12)\] | – | – |
| primsrc\_cookng | \[Original\] Primary source of energy for cooking | 1 | Firewood, chips, & crop residue |
|  |  | 2 | LPG |
|  |  | 3 | Other natural gas |
|  |  | 4 | Dung cake |
|  |  | 5 | Kerosene |
|  |  | 6 | Coke / coal |
|  |  | 7 | Gobar gas |
|  |  | 8 | Other biogas |
|  |  | 9 | Others\* (as per [microdata.gov.in](http://microdata.gov.in) this is the label for this value, but as per the TUS 2019 report this does not exist) |
|  |  | 10 | Charcoal |
|  |  | 11 | Electricity (incl. generated by solar / wind power generators) |
|  |  | 12 | No cooking arrangement |
|  |  | 19 | Others\* (as per [microdata.gov.in](http://microdata.gov.in) this label is blank, but as per the TUS 2019 report this is supposed to represent other fuel types) |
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
| type\_strctrdwlng | \[Original\] Type of structure of the dwelling unit | 1 | Kutcha |
|  |  | 2 | Semi-pucca |
|  |  | 3 | Pucca |
|  |  | 9 | No dwelling |
| any5yrplusneedbutnospzcare | \[Original\] If the household has anyone of age 5 years and above needing special care but no caregiver is available | 1 | Yes |
|  |  | 2 | No |
| nsc | \[Original\] NSC | – | – |
| mult | \[Original\] Multiplier used to help generate estimates like state-wise averages | – | – |
<br>
<br>
# **Level 4 (person level)**

| Variable name | Description | Value labels | Value descriptions |
| :---- | :---- | :---- | :---- |
| huid | \[Created\] A 7-digit unique ID for each household surveyed | – | – |
| puid | \[Created\] A 9-digit unique ID for each household member on whom data was collected | – | – |
| sch\_id | \[Original\] Schedule ID | – | – |
| fsu | \[Original\] First Stage Sampling (FSU) the observation belongs to; each value is 5-digits long | – | – |
| sch | \[Original\] Schedule | – | – |
| survey\_yr | \[Original\] Year the survey was conducted | – | – |
| sector | \[Original\] Whether the region was rural or urban | 1 | Rural |
|  |  | 2 | Urban |
| nssregion | \[Original\] A 3-digit code for NSS regions. First 2 digits represent state and last one represents sub-region in state; search for NSS Regions to find documentation or refer to PDFs included alongside OpenCity data to know the codes for the states. WARNING: Some software may read the variable as numeric-type instead of character-type because of which leading zeros may disappear (e.g. 071 \> 71\) and the values become 2-digits long instead of being 3-digits long | – | – |
| district | \[Original\] Code for districts. NOTE: Codes reused / restart for every new state e.g. dist A of state A & dist B of state B may both be coded as 1 | – | – |
| stratum | \[Original\] Strata as per survey design. Similar to the district variable, values are reused for each nssregion e.g. nssregion 351 and 281 can both have a strata called 1\. Contains out-of-bound values (e.g. 99\) that may have specific denotation | – | – |
| substratum | \[Original\] Substratas as per survey design. Similar to the district variable, values are reused for each stratum. e.g. stratum 1 and stratum 2 can both have a substratum called 1 | – | – |
| subround | \[Original\] Period of the year the survey was conducted in, essentially which quarter of the year it was conducted in | 1 | January – March 2019 |
|  |  | 2 | April – June 2019 |
|  |  | 3 | July – September 2019 |
|  |  | 4 | October – December 2019 |
| fodsubregion | \[Original\] NSS field operations division sub-region. WARNING: For 2019, this contains both numeric and string codes e.g. MIZ and 0822\. Also some software may read parts of the variable as numeric-type instead of character-type because of which leading zeros may disappear (e.g. 0822 \> 822\) and the values become 3-digits long instead of being 4-digits long | – | – |
| houshold\_nmbr | \[Original\] Serial number of the household surveyed in a given FSU. Since max 14 were surveyed per FSU this ranges from 1 to 14 | – | – |
| level | \[Original\] Level of data, in this case 4 | – | – |
| hhmember\_nmbr | \[Original\] Roster number or serial number of a person from the household roster. Goes upto 2-digits and similar to household number is not unique to each observation | – | – |
| age | \[Original\] Age of the household member | – | – |
| relationtoinformnt | \[Original\] Relation of the informant to the household member. NOTE: Value definitions differ between the TUS report and [microdata.gov.in](http://microdata.gov.in), TUS report definitions are retained due to it matching with the data | 01 or 1 | As per TUS report, this represents ‘Self’ |
|  |  | 02 or 2 | As per TUS report, this represents ‘Other Household Members’ |
|  |  | 03 or 3 | As per TUS report, this represents ‘Not a member of the household but closely associated with the household’ |
|  |  | NR | As per TUS report, this represents ‘Information cannot be collected’ |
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
| nsc | \[Original\] NSC | – | – |
| mult | \[Original\] Multiplier used to help generate estimates like state-wise averages | – | – |
<br>
<br>
# **Level 5 (time-slot level)**

| Variable name | Description | Value labels | Value descriptions |
| :---- | :---- | :---- | :---- |
| huid | \[Created\] A 7-digit unique ID for each household surveyed | – | – |
| puid | \[Created\] A 9-digit unique ID for each household member on whom data was collected | – | – |
| sch\_id | \[Original\] Schedule ID | – | – |
| fsu | \[Original\] First Stage Sampling (FSU) the observation belongs to; each value is 5-digits long | – | – |
| sch | \[Original\] Schedule | – | – |
| survey\_yr | \[Original\] Year the survey was conducted | – | – |
| sector | \[Original\] Whether the region was rural or urban | 1 | Rural |
|  |  | 2 | Urban |
| nssregion | \[Original\] A 3-digit code for NSS regions. First 2 digits represent state and last one represents sub-region in state; search for NSS Regions to find documentation or refer to PDFs included alongside OpenCity data to know the codes for the states. WARNING: Some software may read the variable as numeric-type instead of character-type because of which leading zeros may disappear (e.g. 071 \> 71\) and the values become 2-digits long instead of being 3-digits long | – | – |
| district | \[Original\] Code for districts. NOTE: Codes reused / restart for every new state e.g. dist A of state A & dist B of state B may both be coded as 1 | – | – |
| stratum | \[Original\] Strata as per survey design. Similar to the district variable, values are reused for each nssregion e.g. nssregion 351 and 281 can both have a strata called 1\. Contains out-of-bound values (e.g. 99\) that may have specific denotation | – | – |
| substratum | \[Original\] Substratas as per survey design. Similar to the district variable, values are reused for each stratum. e.g. stratum 1 and stratum 2 can both have a substratum called 1 | – | – |
| subround | \[Original\] Period of the year the survey was conducted in, essentially which quarter of the year it was conducted in | 1 | January – March 2019 |
|  |  | 2 | April – June 2019 |
|  |  | 3 | July – September 2019 |
|  |  | 4 | October – December 2019 |
| fodsubregion | \[Original\] NSS field operations division sub-region. WARNING: For 2019, this contains both numeric and string codes e.g. MIZ and 0822\. Also some software may read parts of the variable as numeric-type instead of character-type because of which leading zeros may disappear (e.g. 0822 \> 822\) and the values become 3-digits long instead of being 4-digits long | – | – |
| houshold\_nmbr | \[Original\] Serial number of the household surveyed in a given FSU. Since max 14 were surveyed per FSU this ranges from 1 to 14 | – | – |
| level | \[Original\] Level of data, in this case 5 | – | – |
| hhmember\_nmbr | \[Original\] Roster number or serial number of a person from the household roster. Goes upto 2-digits and similar to household number is not unique to each observation | – | – |
| age | \[Original\] Age of the household member | – | – |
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

