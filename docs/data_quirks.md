


# NWS Payload Data Quirks 


1.
    a.
        line 70 includes a field named "areaDesc" contains multiple counties combined into one string (Seperated by semicolons)
    
    b.
        Lines 71-81 contain a nested JSON list named "geocode.UGC". We must parse the data so we can store each geographic location as its own row in a normalized child table ('alert_zones') linked to the parent alert using SQLite.
    
    c. NOTE 
        Because weather updates are low-traffic / volume, Python is an appropriate language to split the data. 
        
    d. CONSIDER
        future data pipeline Go -> PostgreSQL with comprehensive description of when to use Go over Python. high-traffic, multi writer infrastructure stack.

2.
    Line 104 contains a field named "description" that is a large string containing \n line breaks and headings written inside the text. Putting the string inside a single SQLite cell would not query cleanly.
    
    We will use Python pattern matching (regex) during our 'transform' to parse out the *What..., *Where.. etc into 'what_summary', 'where_summary', etc. to be stored in SQLite.

3.
    Line 88 contains a field "references" that is an empty list in this instance. 

    Line 107 contains a field "note" that is null in this instance 

    a. 
        Python converts 'null' to a value of 'None'. Calling .split() or regex on None crashes with an error unless code checks for None first.
    
    b.
        When a column is 'NOT NULL' in SQLite, inserting a 'null' value will fail. Schema must distinguish truly required fields (NOT NULL) from optional ones.


