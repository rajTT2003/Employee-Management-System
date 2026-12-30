-- UP
IF NOT EXISTS (
    SELECT 1
    FROM core.Countries
    WHERE CountryCode = 'JM'
)
BEGIN
    INSERT INTO core.Countries (CountryCode, CountryName, CurrencyCode)
    VALUES ('JM', 'Jamaica', 'JMD');
END;

MERGE config.PayFrequencies AS target
USING (
    VALUES
        ('Weekly', 52),
        ('Fortnightly', 26),
        ('Semi-Monthly', 24),
        ('Monthly', 12)
) AS source (FrequencyName, PeriodsPerYear)
ON target.FrequencyName = source.FrequencyName
WHEN NOT MATCHED THEN
    INSERT (FrequencyName, PeriodsPerYear)
    VALUES (source.FrequencyName, source.PeriodsPerYear);

-- DOWN
DELETE FROM config.PayFrequencies
WHERE FrequencyName IN
    ('Weekly', 'Fortnightly', 'Semi-Monthly', 'Monthly');

DELETE FROM core.Countries
WHERE CountryCode = 'JM';
