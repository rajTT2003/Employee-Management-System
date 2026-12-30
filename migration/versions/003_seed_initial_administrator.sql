-- UP
IF NOT EXISTS (
    SELECT 1
    FROM security.Users
    WHERE Email = 'rajairethomas10@gmail.com'
)
BEGIN
    INSERT INTO security.Users (Email, PasswordHash, IsActive)
    VALUES (
        'rajairethomas10@gmail.com',
        '$2b$12$MTSxvwnYytIORJb447R3IOLIar448AYe3c2GorCnAdHTDHg7Bjobm',
        1
    );
END;

MERGE security.UserRoles AS target
USING (
    SELECT u.UserId, r.RoleId
    FROM security.Users u
    CROSS JOIN security.Roles r
    WHERE u.Email = 'rajairethomas10@gmail.com'
      AND r.RoleName = 'Administrator'
) AS source (UserId, RoleId)
ON target.UserId = source.UserId
   AND target.RoleId = source.RoleId
WHEN NOT MATCHED THEN
    INSERT (UserId, RoleId)
    VALUES (source.UserId, source.RoleId);

-- DOWN
DELETE ur
FROM security.UserRoles ur
INNER JOIN security.Users u
    ON u.UserId = ur.UserId
INNER JOIN security.Roles r
    ON r.RoleId = ur.RoleId
WHERE u.Email = 'rajairethomas10@gmail.com'
  AND r.RoleName = 'Administrator';

DELETE FROM security.Users
WHERE Email = 'rajairethomas10@gmail.com';
