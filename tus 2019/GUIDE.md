# **TUS 2019 Download & Processing Instructions**

1. Go to [data.opencity.in/dataset/national-time-use-survey-2019](http://data.opencity.in/dataset/national-time-use-survey-2019)  
2. Download the *Level 1*, *Level 2*, *Level 3*, *Level 4*, *Level 5 Part 1*, *Level 5 Part 2*, and *Level 5 Part 3* CSVs / zipped CSVs  
3. Unzip any files that are zipped, move all of them to a new folder, and copy the folder path  
4. Run the Python script for TUS 2019 from your command-line and enter the folder path when prompted  
5. Provided there are no unexpected issues the script will execute, process your data, and spit out processed (and usable) datasets. Execution time should be around 7-8 minutes minimum
6. Optional but if you want to merge district names and state names to the dataset—
    1. For state names—
        1. Create a temporary variable called `state_code` that is composed of the first two digits from the values in the `nssregion` variable
        2. Merge `state_name` from *tus2019_states.csv* using the `state_code` variable that is common in both the dataset and the CSV
    2. For district names—
        1. If you haven’t then create the `state_code` variable as mentioned above
        2. Create a temporary variable called `district_code` using `state_code` and `district` variables. Convert both to integer-type variable and then a string or character-type, before joining both with a simple dash e.g. 1-11 where 1 is the state code and 11 is the district code
        3. Merge `district_name` from *tus2019_districts.csv* using the `district_code` variable that is common in both the dataset and the CSV

Please note that at the moment the Level 5 output is exactly one observation short compared to the official data.

The processed Level 5 data[^1] will form the core of your analysis and is at the slot-and-individual level i.e. each row or entry represents one ‘time slot’ in which the activities performed by an individual and related data are recorded. Use the `huid` variable to pull household-level data (from Levels 1 and 3\) and `puid` for individual-level data (from Levels 2 and 4\) to complement your analysis with additional variables.


[^1]: *Please note that Level 5 data was transformed from activity-slot-individual level (i.e. each row or entry represented a single activity, recorded at a specific time slot, for a particular individual) to slot-individual level (each row or entry representing a specific time slot, for a particular individual)—as a result of this the activity serial number column, which denoted the order of the activities, was rendered obsolete and thus dropped from the final version of the dataset*