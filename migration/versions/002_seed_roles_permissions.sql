-- UP
MERGE security.Roles AS target
USING (
    VALUES
        ('Administrator', 'System-wide administrator'),
        ('HR Manager', 'Human resources manager'),
        ('Payroll Manager', 'Payroll processing manager'),
        ('Employee', 'Standard employee')
) AS source (RoleName, Description)
ON target.RoleName = source.RoleName
WHEN NOT MATCHED THEN
    INSERT (RoleName, Description)
    VALUES (source.RoleName, source.Description);

MERGE security.Permissions AS target
USING (
    VALUES
        ('employees.view', 'View employee records'),
        ('employees.manage', 'Create and update employee records'),
        ('attendance.view', 'View attendance records'),
        ('attendance.manage', 'Create and update attendance records'),
        ('payroll.view', 'View payroll records'),
        ('payroll.process', 'Process payroll'),
        ('payroll.approve', 'Approve payroll'),
        ('payroll.finalize', 'Finalize payroll'),
        ('users.manage', 'Manage users'),
        ('roles.manage', 'Manage roles and permissions'),
        ('settings.manage', 'Manage system settings')
) AS source (PermissionName, Description)
ON target.PermissionName = source.PermissionName
WHEN NOT MATCHED THEN
    INSERT (PermissionName, Description)
    VALUES (source.PermissionName, source.Description);

MERGE security.RolePermissions AS target
USING (
    SELECT r.RoleId, p.PermissionId
    FROM security.Roles r
    CROSS JOIN security.Permissions p
    WHERE r.RoleName = 'Administrator'
) AS source (RoleId, PermissionId)
ON target.RoleId = source.RoleId
    AND target.PermissionId = source.PermissionId
WHEN NOT MATCHED THEN
    INSERT (RoleId, PermissionId)
    VALUES (source.RoleId, source.PermissionId);

MERGE security.RolePermissions AS target
USING (
    SELECT r.RoleId, p.PermissionId
    FROM security.Roles r
    INNER JOIN security.Permissions p
        ON p.PermissionName IN
        (
            'employees.view',
            'employees.manage',
            'attendance.view',
            'attendance.manage'
        )
    WHERE r.RoleName = 'HR Manager'
) AS source (RoleId, PermissionId)
ON target.RoleId = source.RoleId
    AND target.PermissionId = source.PermissionId
WHEN NOT MATCHED THEN
    INSERT (RoleId, PermissionId)
    VALUES (source.RoleId, source.PermissionId);

MERGE security.RolePermissions AS target
USING (
    SELECT r.RoleId, p.PermissionId
    FROM security.Roles r
    INNER JOIN security.Permissions p
        ON p.PermissionName IN
        (
            'employees.view',
            'attendance.view',
            'payroll.view',
            'payroll.process',
            'payroll.approve',
            'payroll.finalize'
        )
    WHERE r.RoleName = 'Payroll Manager'
) AS source (RoleId, PermissionId)
ON target.RoleId = source.RoleId
    AND target.PermissionId = source.PermissionId
WHEN NOT MATCHED THEN
    INSERT (RoleId, PermissionId)
    VALUES (source.RoleId, source.PermissionId);

MERGE security.RolePermissions AS target
USING (
    SELECT r.RoleId, p.PermissionId
    FROM security.Roles r
    INNER JOIN security.Permissions p
        ON p.PermissionName IN
        (
            'attendance.view',
            'payroll.view'
        )
    WHERE r.RoleName = 'Employee'
) AS source (RoleId, PermissionId)
ON target.RoleId = source.RoleId
    AND target.PermissionId = source.PermissionId
WHEN NOT MATCHED THEN
    INSERT (RoleId, PermissionId)
    VALUES (source.RoleId, source.PermissionId);

-- DOWN
DELETE rp
FROM security.RolePermissions rp
INNER JOIN security.Roles r ON r.RoleId = rp.RoleId
WHERE r.RoleName IN
    ('Administrator', 'HR Manager', 'Payroll Manager', 'Employee');

DELETE FROM security.Permissions
WHERE PermissionName IN
(
    'employees.view',
    'employees.manage',
    'attendance.view',
    'attendance.manage',
    'payroll.view',
    'payroll.process',
    'payroll.approve',
    'payroll.finalize',
    'users.manage',
    'roles.manage',
    'settings.manage'
);

DELETE FROM security.Roles
WHERE RoleName IN
    ('Administrator', 'HR Manager', 'Payroll Manager', 'Employee');
