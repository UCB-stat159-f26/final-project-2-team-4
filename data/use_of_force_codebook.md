# Use of Force Codebook

| # | Variable | Full Name | Description | Data Type | Missing Values | Details |
|---|----------|-----------|-------------|-----------|----------------|---------|
|1|`Incident Number`|Incident Number|Identifier assigned to the incident.|Numeric/Identifier|Not verified|Multiple use-of-force records can share the same incident number.|
|2|`Subject_Incident Number`|Subject-Incident Number|Identifies the subject within an incident.|Numeric/Identifier|Blank/NA|Use with `Incident Number` to group records for the same subject and incident. Values can appear with a decimal, such as `1957.0`.|
|3|`Sex`|Subject Sex|Records the sex of the subject.|Categorical/String|Not verified|Example: `Male`.|
|4|`Race`|Subject Race|Records the race category assigned to the subject in the dataset.|Categorical/String|Not verified|Example: `White`.|
|5|`Subject Role`|Subject Role|Describes the subject’s recorded role in the incident.|Categorical/String|Not verified|Example: `Arrested`. The analysis uses `Subject Arrested` for the yes/no arrest outcome.|
|6|`Subject Age`|Subject Age|Records the subject’s age in years.|Numeric|Not verified|Values can appear with a decimal, such as `29.0`.|
|7|`Block Address`|Block Address|Records the block-level location associated with the incident.|String|Not verified|The field describes the incident location at the block level.|
|8|`City`|City|Indicates the city associated with the incident location.|Categorical/String|Not verified|The file includes locations outside Berkeley, such as `Oakland`.|
|9|`Use of Force Number`|Use of Force Number|Identifier assigned to a recorded use-of-force entry.|Numeric/Identifier|Not verified|A subject can have multiple force entries within one incident.|
|10|`Officer_Incident Number`|Officer-Incident Number|Identifies the officer in the context of an incident.|Numeric/Identifier|Not verified|Different officers can have separate entries for the same subject and incident.|
|11|`Officer Role`|Officer Role|Describes the officer’s recorded role in the incident.|Categorical/String|Not verified|Examples include `Primary Officer` and `Cover Officer`.|
|12|`Use of Force Level`|Use of Force Level|Records the assigned level of force.|Ordinal/Categorical|Not verified|Stored as labels such as `Level 2`, sometimes with trailing spaces. The analysis retains Levels 1–4.|
|13|`Use of Force Type`|Use of Force Type|Describes the specific type of force recorded.|Categorical/String|Not verified|Example: `Level 2 Handgun Pointed`. The analysis standardizes selected spelling and spacing variants before grouping.|
|14|`OccurredDate`|Occurrence Date|Records the date of the incident.|Date/String|Not verified|Dates in the project snapshot use `YYYY-MM-DD` format.|
|15|`Subject Arrested`|Subject Arrested|Indicates whether the subject was recorded as arrested.|Binary/Categorical|Not verified|The analysis standardizes labels and keeps `Yes` and `No`. It checks that arrest status agrees across retained records for each subject and incident.|
|16|`Use of Force Reason`|Use of Force Reason|Describes the recorded reason or circumstance for the use of force.|Categorical/String|Not verified|Example: `Block Search`.|
|17|`Subject Altered State`|Subject Altered State|Records the altered-state classification for the subject.|Categorical/String|Not verified|`None detected` is a recorded category.|
|18|`NonBerkeley Address`|Non-Berkeley Address Flag|Indicates whether the recorded location is outside Berkeley.|Boolean|Not verified|Despite the column name, the observed value is a flag. The Oakland example is marked `True`.|