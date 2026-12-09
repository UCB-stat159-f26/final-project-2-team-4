# Arrests Codebook

| # | Variable | Full Name | Description | Data Type | Missing Values | Details |
|---|----------|-----------|-------------|-----------|----------------|---------|
| 1 | Statute | Statute | The statute code of each charge of the arrest. | String | Blank space | An arrest can have more than one charge, separated by ";". Some codes end with "- F" or "- M", which seems to indicate felony or misdemeanor. Warrants are coded as "Warr - Out" or "Warr - BPD". |
| 2 | Statute_Description | Statute Description | The description of each charge of the arrest. | String | Blank space | The descriptions follow the same order as the codes in Statute, separated by ";". |
| 3 | Statute_Type | Statute Type | The law the statute of each charge belongs to. | String | Blank space | The options are Penal Code, Health and Safety, and Vehicle Code, separated by ";" when there is more than one charge. |
| 4 | Date_and_Time | Date and Time of the Arrest | The date and time the arrest happened. | Integer | No missing values. | Stored in milliseconds since January 1, 1970 (UTC). It has to be converted to date and time in Pacific time. The data goes from October 31 to November 25, 2026. |
| 5 | Arrest_Number | Arrest Number | Unique identifier of the arrest. | Integer | No missing values. | No additional details needed. |
| 6 | Arrest_Type | Type of Arrest | The type of arrest that was made. | String | No missing values. | The options are On-View Arrest IBR, Summoned/Cited IBR, and Taken into Custody IBR. |
| 7 | Date_of_Birth | Date of Birth | The date of birth of the arrested person. | Date YYYY-MM-DD | No missing values. | Personal information. It is used together with Subject to identify the same person across arrests. |
| 8 | Eyes | Eye Color | The eye color of the arrested person. | String | Blank space | The options are Black, Blue, Brown, Gray, Green, and Hazel. |
| 9 | Subject | Subject | The name of the arrested person. | String | No missing values. | Personal information. It is not shown in the analysis. |
| 10 | Age | Age | The age of the arrested person. | Integer | No missing values. | No additional details needed. |
| 11 | Hair | Hair Color | The hair color of the arrested person. | String | Blank space | The options are Bald, Black, Blond/Strawberry, Brown, Gray/Part Gray, Green, Red/Auburn, and White. |
| 12 | Height | Height | The height of the arrested person. | String | Missing values coded as " ft.  in.". | Written in feet and inches, for example "5 ft. 11 in.". |
| 13 | Race | Race | The race of the arrested person. | String | No missing values. | The options are Asian, Asian Indian, Black, Hispanic, Other, and White. |
| 14 | Sex | Sex | The sex of the arrested person. | String | No missing values. | The options are Female, Male, and Non-Binary. |
| 15 | Weight | Weight | The weight of the arrested person. | Numeric | Blank space | No additional details needed. |
| 16 | Case_Number | Case Number | The case number of the incident related to the arrest. | String | No missing values. | Some arrests share the same case number. It matches the Incident_Number in the Calls for Service data. |
| 17 | ObjectId | Object ID | Row identifier of the dataset. | Integer | No missing values. | No additional details needed. |
