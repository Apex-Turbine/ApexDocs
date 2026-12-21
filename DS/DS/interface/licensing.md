# Licensing Dialogs

When launched, one of the first initialization steps the **APEX DS** application performs is displaying the **Splash Dialog** window shown below. This window disappears automatically after a short timeout, or can be dismissed immediately when there are no licensing issues.

The Splash Dialog displays a summary of the application's version, build, and current licensing status. It can also be reopened at any time by selecting **About** under the **Help** menu.

![Example Splash Dialog (DV shown, others similar)](../images/interface/images/licensing-883f794f.png)

*Example Splash Dialog (DV shown, others similar)*

## Modern ApexLM Configuration (`http://127.0.0.1:27887/`)

On builds using **[APEX License Manager (`ApexLM`)](../../../License%20Manager/README.md)** (**APEX LM Daemon** & **APEX LM Server Daemon**):

- Clicking **Configure** on the Splash/About dialog (or choosing **Open Configuration** in **ApexLM Tray**) launches the **ApexLM Web Administration UI** at **`http://127.0.0.1:27887/`** in your system web browser (communicating with the local **APEX LM Daemon** on TCP port `27884`).
- Within the Web UI you can:
    - View **Overview** (your workstation's **Host ID**, download a license request file, check active mode `LOCAL` / `PASSTHROUGH`, and inspect installed licenses).
    - Under **Configuration**, upload/install your **APEX license file** or configure **`Passthrough`** forwarding to a central floating **APEX License Manager** server (`TCP 27885`/`27886`).
    - Inspect **Records** (version ceilings, channel pools `<VENDOR>_CHANNELS` / `ANY_CHANNELS`, `AEROPLOTS`, and boolean flags `PARAMETER_SERVER`, `RWX_COMPRESSION`, `DS_MANAGER`), live **Usage**, connected **Clients**, **Log**, and **Audit** trails.
    - Request durable **Offline Reservations** (up to **30 days**) under the **Reserve** tab ([Web Admin UI & Reservations](../../../License%20Manager/web-ui-and-reservations.md)), or administer headlessly with **[`ApexLM_CLI`](../../../License%20Manager/cli-reference.md)**.
- Running **APEX DS** in simulated input mode (`simul`) permits evaluation without checking out hardware channel or DS feature licenses.

---

## Legacy FlexNet License Configuration Dialogs *(Discontinued October 2027)*

> [!WARNING]
> Legacy **FLEXlm / FlexNet (`lmgrd`, `27000@host`, and `.lic` files)** licensing will be **discontinued as of October 2027**. All future **APEX DS** releases use **[APEX License Manager (`ApexLM`)](../../../License%20Manager/README.md)**.

In legacy FlexNet (`27000@host`) builds, clicking **Configure** opens the FlexNet License Configuration dialog shown below. This dialog configures the active licensing mode and mode-specific options.

Administrators can protect changes with a password via the **Password** button (requiring the stored password before modifying settings). Selecting **Unlicensed** mode still allows many APEX DS suite applications to execute with reduced or simulator-only functionality.

### Node Locked Licensing

In this mode, the APEX DS application is licensed using an APEX-provided Flexera FlexNET format license file:

> - Install the software if not already installed.
> - Run the software and invoke the license configuration dialog from the initial splash screen.
> - Record the Host ID from the registration window and provide it to APEX, Inc.
> - APEX returns a `.lic` license file. Install the file according to the method selected on the license configuration panel (shown below).

![Example License Configuration Dialog: Custom mode](../images/interface/images/licensing-f6d12fcf.png)

*Example License Configuration Dialog: Custom mode*

Node-locked license files can be installed using one of two methods:

> - **Default**: The file must be copied to the `../licenses` directory relative to the main application executable. Keep only the active license file in this folder and remove expired files when updating.
> - **Custom**: The file can be placed in an arbitrary directory on the host OS file system. Its path must be entered in the license configuration dialog.
>
>     > [!NOTE]
>     > The two methods above may behave differently when multiple users share a workstation. **Default** generally works best across user accounts; when using **Custom**, select a directory accessible to all intended users.

### Server Based Licensing

When using FlexNet server-based licensing (`27000@host`), only the license server's IP address or hostname needs to be entered on client workstations (managing `lmgrd` on the server host is covered separately):

![Example License Configuration Dialog: Server mode](../images/interface/images/licensing-74f01761.png)

*Example License Configuration Dialog: Server mode*

APEX DS suite applications support borrowing licenses from configured FlexNet servers. Borrowed licenses behave as temporary node-locked licenses checked out against the server's pool for up to one year, allowing disconnected operation and early return upon reconnecting.

> [!NOTE]
> Always configure the APEX application as intended for disconnected use before performing the borrow operation so all required channel and feature counts are checked out.

### Legacy Activation-Code Mode

Legacy FlexNet installations also supported a node-locked activation-code mode using short alphanumeric code groups instead of `.lic` files:

![Example Legacy Activation-Code Dialog](../images/interface/images/licensing-08abb04a.png)

*Example Legacy Activation-Code Dialog*

APEX, Inc. maintained a legacy activation server supporting activation requests, processing response codes, canceling pending requests, and returning licenses to reclaim credit. Contact APEX support if you need assistance migrating a legacy activation to **APEX License Manager (`ApexLM`)**.

> [!WARNING]
> Do not reset or remove legacy stored activations unless explicitly instructed by APEX support.

---

## License Agreement

The License Agreement dialog is displayed when a new software release is first run and can also be opened manually from the Splash Dialog window. Users must accept the agreement text to continue using **APEX DS**. See the full **[Software License Agreement & Release Policies](../../../Release%20Policies/software-license-agreement.md)**.

![Example License Agreement Dialog](../images/interface/images/licensing-8bde7052.png)

*Example License Agreement Dialog*
