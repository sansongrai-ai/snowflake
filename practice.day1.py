SELECT
  *
FROM
  "BOOTCAMP"."TEST"."DAILY"
LIMIT
  10;

  list @BOOTCAMP.TEST.S3_STAGE


  create table data(
id INT,
name varchar (50)
  )

copy into BOOTCAMP.TEST.DATA
from @BOOTCAMP.TEST.S3_STAGE/data.csv
FILE_FORMAT=(TYPE= 'CSV')
PATTERN= '.*.csv';


select * from data

 create table data_1(
id INT,
name varchar (50)
  )

list @BOOTCAMP.TEST.S3_STAGE
  

copy into BOOTCAMP.TEST.DATA_1
from @BOOTCAMP.TEST.S3_STAGE/data
FILE_FORMAT=(TYPE= 'CSV')
PATTERN= '.*.csv';


select * from data_1;