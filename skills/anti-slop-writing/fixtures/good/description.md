# Sync service

The sync service copies project files to the backup store. The service starts after a user saves a file.

The service records each completed copy in the audit log. This record includes the file ID, version, and completion time.
