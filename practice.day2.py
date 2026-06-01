SELECT
  *
FROM
  "BOOTCAMP1"."TEST"."KESHAB"
LIMIT
  10;

  list @BOOTCAMP1.TEST.S3_STAGE

    create table data(
id INT,
name varchar (50)
  )

copy into BOOTCAMP1.TEST.DATA
from @BOOTCAMP1.TEST.S3_STAGE/data.csv
FILE_FORMAT=(TYPE= 'CSV')
PATTERN= '.*.csv';

select * from data

 list @BOOTCAMP1.TEST.S3_STAGE

  create table data_1(
id INT,
name varchar (50)
  )

  
copy into BOOTCAMP1.TEST.DATA_1
from @BOOTCAMP1.TEST.S3_STAGE/data
FILE_FORMAT=(TYPE= 'CSV')
PATTERN= '.*.csv

select * from data_1;

create or replace table listing_variant (PARQUET_RAW VARIANT)

copy into listing_variant from (SELECT $1 from   @BOOTCAMP1.TEST.S3_STAGE/input/listing) 
FILE_FORMAT=(TYPE= 'PARQUET')
PATTERN= '.*.parquet';

select * from listing_variant;

create table listing(
	listid integer,
	sellerid integer,
	eventid integer,
	dateid smallint,
	numtickets smallint,
	priceperticket decimal(8,2),
	totalprice decimal(8,2),
	listtime timestamp);

copy into listing from (SELECT $1:listid, $1:sellerid,$1:eventid, $1:dateid,$1:numtickets, $1:priceperticket,$1:totalprice, $1:listtime from  @BOOTCAMP1.TEST.S3_STAGE/input/listing) 
FILE_FORMAT=(TYPE= 'PARQUET')
PATTERN= '.*.parquet';

select * from listing;

create table emp1(
id INT,
name varchar(50)
)

copy into emp1 
from  @BOOTCAMP1.TEST.S3_STAGE/pipe.txt
FILE_FORMAT=(TYPE= 'CSV' FIELD_DELIMITER = '|')
PATTERN= '.*.txt';

select * from emp1;
select $1 from emp1; 
select $2 from emp1; 
