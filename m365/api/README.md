> 发件人 sender 必须是 Exchange Online 里已经licensed的邮箱




## Prerequisites

For app-only (`client_credentials`) email sending via `/users/{sender}/sendMail`:

0. Register an application in Microsoft Entra ID and create a client secret.
1. 在 App registrations → `API permissions` → `Add a permission` → Microsoft Graph → Application permissions，勾选 `Mail.Send`。
2. 点击 `Grant admin consent for <tenant name>`。


