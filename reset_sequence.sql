BEGIN;
SELECT setval(pg_get_serial_sequence('"supplier_table"','id'), coalesce(max("id"), 1), max("id") IS NOT null) FROM "supplier_table";
SELECT setval(pg_get_serial_sequence('"category_table"','id'), coalesce(max("id"), 1), max("id") IS NOT null) FROM "category_table";
SELECT setval(pg_get_serial_sequence('"account_payable"','id'), coalesce(max("id"), 1), max("id") IS NOT null) FROM "account_payable";
SELECT setval(pg_get_serial_sequence('"account_payable_detail"','id'), coalesce(max("id"), 1), max("id") IS NOT null) FROM "account_payable_detail";
SELECT setval(pg_get_serial_sequence('"invoice_table"','id'), coalesce(max("id"), 1), max("id") IS NOT null) FROM "invoice_table";
SELECT setval(pg_get_serial_sequence('"invoice_detail"','id'), coalesce(max("id"), 1), max("id") IS NOT null) FROM "invoice_detail";
SELECT setval(pg_get_serial_sequence('"product_list_supplier_table"','id'), coalesce(max("id"), 1), max("id") IS NOT null) FROM "product_list_supplier_table";
COMMIT;
