# Linux Configuration Manager (LCM)

[![debian-12](https://github.com/skosachiov/lcm/actions/workflows/debian-12.yml/badge.svg)](https://github.com/skosachiov/lcm/actions/workflows/debian-12.yml)
[![debian-13](https://github.com/skosachiov/lcm/actions/workflows/debian-13.yml/badge.svg)](https://github.com/skosachiov/lcm/actions/workflows/debian-13.yml)
[![ubuntu-22.04](https://github.com/skosachiov/lcm/actions/workflows/ubuntu-22.04.yml/badge.svg)](https://github.com/skosachiov/lcm/actions/workflows/ubuntu-22.04.yml)
[![ubuntu-24.04](https://github.com/skosachiov/lcm/actions/workflows/ubuntu-24.04.yml/badge.svg)](https://github.com/skosachiov/lcm/actions/workflows/ubuntu-24.04.yml)
[![ubuntu-26.04](https://github.com/skosachiov/lcm/actions/workflows/ubuntu-26.04.yml/badge.svg)](https://github.com/skosachiov/lcm/actions/workflows/ubuntu-26.04.yml)
[![rocky-9](https://github.com/skosachiov/lcm/actions/workflows/rocky-9.yml/badge.svg)](https://github.com/skosachiov/lcm/actions/workflows/rocky-9.yml)
[![rocky-10](https://github.com/skosachiov/lcm/actions/workflows/rocky-10.yml/badge.svg)](https://github.com/skosachiov/lcm/actions/workflows/rocky-10.yml)

<img src="https://github.com/skosachiov/lcm/blob/main/lcm.png" width="200" height="250">

# License

This file is part of Linux Configuration Manager (LCM).

Linux Configuration Manager (LCM) is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

Linux Configuration Manager (LCM) is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU General Public License for more details.

You should have received a copy of the GNU General Public License
along with Linux Configuration Manager (LCM).  If not, see <https://www.gnu.org/licenses/>.

<a name="Introduction"></a>
# Introduction

## Briefly

*The objective of the project is to provide management capabilities (similar to SCCM) for various types of devices operating in a corporate environment. Information security is the primary focus of development. Roles come with default settings that can be dynamically overridden using rules from the "inventories" folder based on subnet, host group (organizational unit or branch), operating system, etc. Git enables lifecycle management through a GitOps approach. [Roles](#Roles) (policies) can also be used separately.*

## Fast start

See "Demonstration of secure-boot".

## More details

Consider the challenge of managing an extensive fleet of user devices. For example, the French National Gendarmerie oversees 100,000 workstations, and the government of Schleswig-Holstein has approved migrating 30,000 computers to Linux and LibreOffice. This project proposes using only two simple yet widely adopted tools for this purpose: Git and Ansible. Several arguments support this approach:

* The job market offers many Ansible specialists whose salaries are not excessively high.
* Ansible includes an ansible-pull mode, which drastically reduces the load on the management server. A single server can manage tens of thousands of devices.
* Adherence to the KISS principle (Unix philosophy).
* Git provides version control and GitOps-style management.

While numerous solutions exist for specific workstation administration tasks (e.g., Ansible Galaxy), a comprehensive solution is lacking. Systems such as Foreman and Saltstack are available, but Puppet is outdated, and Salt is complex and not yet widely adopted. AWX (Ansible Tower) is suitable for servers in push mode. This project offers a complete solution reminiscent of SCCM in the Windows world, where Ansible replaces PowerShell DSC, with the added benefit of Git version control.

Additionally, the project includes inventory templates, which are essential for implementing dynamic device inventory in ansible-pull mode. These templates are designed to suit the needs of most enterprises.

Security tasks are partially derived from ComplianceAsCode and OpenSCAP but have been adapted to allow administrators to refine the code in Git as part of their daily routines. The roles feature user-readable templates and variables, distinguishing them from ComplianceAsCode.

Security, as a top priority, is addressed comprehensively. Information leakage is mitigated by the "dlp" role, which includes USBGuard and disabling WiFi and Bluetooth modules. A broad range of configurations is applied—from remounting "tmp" and "home" with noexec and nodev options to verifying repository lists using key fingerprints. The most valuable feature is mandatory access control, ensuring the integrity and signing of executable files.

Ideally, the enterprise security administrator receives a daily report with "Changed = 0" for each workstation, indicating that all hosts remain in their desired state with no modifications required. "Changed != 0" warrants further investigation.

Profiling is accomplished through a defined set of roles compiled into playbooks:

* workstation (a standard workstation within the enterprise domain)
* mobile-device (a laptop for accessing corporate resources over the internet)
* flash-drive (a bootable USB drive for BYOD)
* distribution-point (a distribution point within an enterprise unit)
* server (a general-purpose server), etc.

Profiles support security facts, such as:

* mandatory_access (AppArmor, SELinux)
* network_auditd (sending auditd data to a log server)
* always_on_display (disabling display lock and shutdown)
* unrestricted_os (users may boot other operating systems)
* fs_userspace (file systems accessible to the user)
* flash_drive (thin client mode on a USB drive)
* dist_upgrade (host forcibly updates all packages), etc.

Examples:

* `echo true > /etc/ansible/facts.d/mandatory_access.fact`
* `echo '"prod"' > /etc/ansible/facts.d/env.fact`
* `echo '"workstation"' > /etc/ansible/facts.d/device.fact`
* `echo '"user"' > /etc/ansible/facts.d/profile.fact`

For security specialists, numerous opportunities exist to coordinate changes and oversee management workflows: code reviews, merge requests, and pull requests. For instance, only a security specialist may commit to the master branch (see Lifecycle). Ansible-pull agents retrieve playbooks from the master branch. Large enterprise divisions have room for creativity—branches and units can address their specific needs in separate Git repositories without compromising baseline security configurations. On-premise solutions like GitLab or Forgejo are well-suited for collaboration.

Initially, several roles handled connections to proprietary systems such as Citrix and ESET antivirus. These roles have been removed from this repository as they are not relevant to most administrators seeking independence from proprietary software. Details for connecting to Microsoft AD domain controllers and Exchange have been retained, as many organizations are still transitioning from MS AD to FreeIPA. Moreover, these roles are also applicable to SambaAD-based controllers.

The project is designed for development in internet environments, with or without corporate repositories. Corporate resource availability is determined dynamically, and roles adjust accordingly.

<a name="Folder structure"></a>
# Folder structure

    ├── inventories         # vars based on various parameters
    │   ├── all             #
    │   │    ├─ group_vars  # vars for certain hosts, for example, for distribution-points
    │   │        └── dp     #
    │   ├── branches        # vars based on Company
    │   ├── ou              # vars based on OU membership
    │   ├── distribution    # vars based on OS distribution
    │   └── subnets         # vars based on Subnet
    │                       #
    ├── roles               # roles
    │   ├── ad-client       #
    │   ├── ansible-client  #
    │   ├── antivirus       #
    │   ├── ...             #
    ├── tests               # test automation
    └── utils               # utilities, git hooks

<a name="Roles"></a>
# Roles

## ad-client

The role prepares a workstation to join a SambaDC or MS AD domain. If you have domain join credentials, you can get full automation. The script for manual attachment is located in /root/realm.sh. FreeIPA client has its own connection mechanism. The role provides additional kerberos logging.

## ansible-client

Ansible-client creates a special user with an authorized key, sets up a sudoers entry, adds a cron job to regularly contact the main ansible git repository.

## antivirus

This role installs and configures a free antivirus suite to run in on-access scan mode and to regularly scan specific folders. The static clamav-dada package is not available in current versions of Ubuntu, and server-side freshclam may require the most recent clamav, so we had to provide the script with an rpm installation. In addition, the script installs onAccess scanning systemd service.

## apt

Apt role controls all packages on a workstation or mobile device, installs Security task checks repos fingerprints.

APT package lists are automatically merged from multiple inventory levels to produce two final lists:

- `var_apt_present` — packages to install.
- `var_apt_absent` — packages to remove.

Each inventory directory can contain:

```
files/apt/present.list
files/apt/absent.list
```

### Inventory Precedence

Inventory levels are processed from lowest to highest priority:

| Priority | Level          | Description                                     |
| -------- | -------------- | ----------------------------------------------- |
| 1        | `all`          | Global package configuration                    |
| 2        | `branches`     | Organization branch                             |
| 3        | `domains`      | Domain-specific configuration                   |
| 4        | `subnets`      | Network-specific configuration                  |
| 5        | `env`          | Environment configuration                       |
| 6        | `devices`      | Hardware or form-factor type                    |
| 7        | `profiles`     | Workstation profile configuration               |
| 8        | `distribution` | Distribution and version-specific configuration |

Each level may contain multiple active directories.

For example:

```
inventories/
├── all/
├── branches/
│   ├── air_transport/
│   └── air_force/
├── domains/
│   ├── green.si.mi/
│   └── red.si.mi/
├── subnets/
│   ├── runner/
│   └── amiens_18_cours_jeanne_darc/
├── env/
│   ├── prod/
│   ├── stage/
│   └── devel/
├── profiles/
│   ├── admin/
│   └── superadmin/
└── distribution/
    ├── Debian/
    │   ├── 12/
    │   └── 13/
    └── Ubuntu/
        ├── 24/
        └── 26/
```

Only applicable inventory directories participate in merging. Missing `.list` files are ignored.

### Merge Rules

1. **Higher priority wins.** Rules from higher-priority levels override lower-priority levels.
2. **Absent wins within a level.** All `present.list` files are processed before all `absent.list` files belonging to the same level.
3. **Packages are matched by name.** Version constraints are ignored during package identity comparison.
4. **Original formatting is preserved.** The winning entry retains its version operator, version number, and parentheses.
5. **Duplicates are eliminated.** Each package appears only once in the final configuration.
6. **Comments and empty lines are ignored.**
7. **Same-state conflicts within a level** are resolved by the configured directory processing order. The last matching entry wins.

### Version Constraints

Package lists support Debian dependency-style version operators:

| Operator | Meaning               |
| -------- | --------------------- |
| `<<`     | Less than             |
| `<=`     | Less than or equal    |
| `=`      | Exactly equal         |
| `>=`     | Greater than or equal |
| `>>`     | Greater than          |

Example `present.list`:

```
curl (>= 9.0)
vim (<< 10.0)
nano
gcc (>= 12.0)
git (= 2.47.0)
```

Version constraints are preserved exactly as specified but are not mathematically combined during merging.

### Merge Example

**1. Global configuration**

`inventories/all/files/apt/present.list`

```
curl (>= 8.0)
vim
nano
firefox
```

**2. Administrator profile**

`inventories/profiles/admin/files/apt/absent.list`

```
firefox
nano
```

**3. Superadministrator profile**

`inventories/profiles/superadmin/files/apt/present.list`

```
firefox
curl (>= 9.0)
```

Both `admin` and `superadmin` belong to the same `profiles` priority level.

Therefore, `firefox` remains absent at this level because `absent` takes precedence over `present`.

**4. Distribution configuration**

`inventories/distribution/Ubuntu/26/files/apt/present.list`

```
firefox
curl (>= 9.5)
```

The `distribution` level has higher priority than `profiles`, so its rules override previous decisions.

### Final Result

```
var_apt_present:
  - curl (>= 9.5)
  - firefox
  - vim

var_apt_absent:
  - nano
```

**Explanation:**

- `curl` — version requirement replaced by `>= 9.5` from the distribution level.
- `firefox` — restored by the distribution level despite being removed by the admin profile.
- `vim` — retained from the global configuration.
- `nano` — removed by the profiles level because no higher-priority rule overrides it.

### Implementation Details

- Merging operates independently for each host.
- Only active inventory directories are processed.
- Package identity is determined by package name, not version.
- Package specifications retain their original formatting.
- Output lists are sorted alphabetically.
- The merge is deterministic and idempotent.
- Compatible with Ansible check mode (`--check`).
- Requires only `ansible-core` functionality.

The merge process does not install or remove packages. It only generates the final `var_apt_present` and `var_apt_absent` variables.

**Note:** Debian dependency-style version constraints may require additional processing before passing entries directly to `ansible.builtin.apt`.

Add a quick usage exampleDocument the directory selection mechanism

## audit

A fairly large role is devoted to setting up an audit. Information security audit is configured in immutable mode, that is, changes require reboot. Additional control is exercised by counting active rules. If the rules are not loaded, the information security officer receives a warning message.

## base-security

Basic device security settings are provided by this role. Corporate and mobile devices are checked and configured daily. Tasks include setting grub security, sudoers, access to various folders and files, checking suid files, and the like.

## base-system

Many small tasks are reduced to one role for setting up the system and the user's working environment. Among them are the installation of corporate certificates, proxy settings, time service, user profile.

## browser

Browser settings moved to a separate role.

## desktop

For convenience, the administrative setting of the user's graphical environment has been moved to a separate role. Here you can pin favorite applications, set desktop wallpaper, set or hide icons in all apps.

## distribution-point

This role is designed to configure and manage regional content distribution points and collect security events.

## dlp

Obviously, the resources of a large enterprise must be protected from leaks. The default dlp setting allows you to connect a keyboard, mouse, headphones, cameras, but blocks any flash drives. The dlp role disables wireless communication modules and some keyjacks radio keyboards. You can always add the necessary devices to the white list.

## fapolicyd

The ansible-controlled version of fapolicyd is an analogue of Applocker on the Windows platform. In addition to the Applocker functions Fapolicy can use file digital signature in combination with IMA/SELinux. In this project, the default fapolicyd role behavior is:
- install fapolicyd
- use whitelist executables using dpkg or rpm database
- use whitelist executables using ansible updated fapolicyd.trust
- prohibit execution of non-whitelisted binary files for regular users
- prevent bytecode and source code from running in runtime environments (OpenJDK, Python, Wine etc.) from the home and tmp folders
- make an exception for root and ansible user
- add executable files from installed deb or rpm to the whitelist daily

## firewall

The firewalld and ufw roles share firewall configuration from inventories/all/files/firewalld/ and settings from inventories/all/vars/firewall.yml. Zones match incoming traffic by source address or interface. Direct rules control outbound traffic in priority order.

The firewalld role loads zones, policies, service definitions, and direct rules. The ufw role uses Jinja2 to translate zones and direct outbound rules into persistent IPv4 and IPv6 rules. Routed policies and masquerading are available with firewalld.

Both roles verify the active firewall and report listening ports that match the inventory blacklist. On Debian-based hosts, they remove conflicting iptables-persistent and netfilter-persistent packages.

## flatpak

Flatpak replaces snap and gives users access to self-contained applications with additional isolation from the file system and the network. In this way, untrusted proprietary applications can be used on the corporate network. In the near future, a role will be added for mirroring external flatpak resources to the corporate network.

## integrity-check

The role configures and controls file integrity checking.

## inventory

The role inventories devices, monitors the health of equipment based on SMART and various voltage and temperature sensors.

## laps

The role of laps is similar to the LAPS service from Microsoft. The difference is that local admin passwords are always encrypted with gpg keys. You can add several gpg keys of information security officers, for example, a master key and a key of a local branch employee. In addition, the data (encrypted passwords) is not stored in the MS AD, but in the network syslog. The role is applied as part of additional security profiles. You may lose access to the device if you don't have network log working and don't have gpg keys to decrypt passwords. If you are absolutely sure, choose: var_laps_dryrun: false.

## mail-client

Evolution is currently being configured to work with EWS services.

## mandatory-access

The SELinux role will be introduced later.

## office

The role is intended for installing and configuring the current version of Libreoffice. Setting and control of macro security level. Choice of Ribbon user interface for all libreoffice applications.

## openvpn-client

The role is designed to securely configure a VPN connection to a corporate network and will be introduced later.

## polkit-restrictions

Events transmitted over d-bus are filtered by this role. The role is related to security.

## pre-tasks

Technical role for dynamic definition of variables.

## print

For each subnet role, connect your own set of printers. See definition of variables.

## remote-assistance

Ansible role produces desktop files in the /usr/share/applications/ folder and creates server no-shell user. Desktop files contain one-liners bash scripts. Desktop files allow to connect in automatic mode reverse forward and direct forward ports over ssh for telework and helpdesk. See https://github.com/skosachiov/linux-remote-assistance repo.

## scap

The role allows information security officers to scan packages installed on users' computers against CVE databases. If the OS distribution is not in a hurry to release fixes for vulnerabilities, you can switch to using self-contained flatpak versions of the software.

## security-modules

At the moment, the role checks the active state of the simplified MAC system apparmor.

## smb-client

For each subnet, network file shares are automatically configured with Kerberos authentication. These can be Samba shares or Windows-based legacy DFS.

## ssh

The secure configuration of the important SSH service has been moved to a separate role.

## terminal-server

The terminal service is provided through XRDP. The role configures accesses, disables insecure protocols, and changes logos.

<a name="Deploy"></a>
# Deploy

## Various options for starting ansible-pull in check mode

`apt install ansible python3-apt`

### Public git

`ANSIBLE_LOG_PATH=/var/log/ansible-pull.log ANSIBLE_DISPLAY_OK_HOSTS=true ANSIBLE_DISPLAY_SKIPPED_HOSTS=true ANSIBLE_FORCE_COLOR=true ansible-pull -i localhost, -c local --check -U https://github.com/skosachiov/lcm.git --tags ws workstation.yml`

`ANSIBLE_LOG_PATH=/var/log/ansible-pull.log ANSIBLE_DISPLAY_OK_HOSTS=true ANSIBLE_DISPLAY_SKIPPED_HOSTS=true ANSIBLE_FORCE_COLOR=true GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=http.extraHeader GIT_CONFIG_VALUE_0="Authorization: Bearer ${TOKEN}" ansible-pull -i localhost, -c local --check -U https://acme.internal/projects/linux/lcm.git --tags ws,sec workstation.yml`

`ANSIBLE_CONFIG=/root/.ansible/pull/lcm/assets/ansible.cfg  ANSIBLE_LOG_PATH=/var/log/ansible-pull.log ANSIBLE_DISPLAY_OK_HOSTS=true ANSIBLE_DISPLAY_SKIPPED_HOSTS=true ANSIBLE_FORCE_COLOR=true ansible-pull -i localhost, -c local --check -d /root/.ansible/pull/lcm -U https://github.com/skosachiov/lcm.git --tags bl workstation.yml`

`ANSIBLE_STDOUT_CALLBACK=lcm_pull_report ANSIBLE_CALLBACK_PLUGINS=/root/.ansible/pull/lcm/assets/callback_plugins ansible-pull -i localhost, -c local --check -d /root/.ansible/pull/lcm --tags bl -U https://github.com/skosachiov/lcm.git workstation.yml`

### Private git

`ANSIBLE_LOG_PATH=/var/log/ansible-pull.log ANSIBLE_DISPLAY_OK_HOSTS=true ANSIBLE_DISPLAY_SKIPPED_HOSTS=true ANSIBLE_FORCE_COLOR=true ansible-pull -i localhost, -c local --check -U https://github_pat_1234...@github.com/private/lcm.git --tags ws workstation.yml`

## Pre tasks for push mode

1. See inventories/distribution/<distribution>/<major_version>/vars for a list of supported platforms.
2. Create deploy user: `groupadd ansible; useradd -m -g ansible ansible`
3. Set password: `passwd ansible`
4. Add ansible to sudoers: `echo "ansible ALL=(ALL) EXEC:ALL, NOPASSWD:ALL" >> /etc/sudoers`
5. (Ubuntu/Debian) apt install openssh-server

## Deploy Master Distribution Point

IP of the master DP must be in vars to avoid errors. It is advisable to perform the configuration in manual mode.

## Deploy Slave Distribution Points

Create host fact: `echo distribution-point > /etc/ansible/facts.d/installation_type.fact`
Slave DP have no ansible gits. IPs of slaves must be in lists to avoid errors.

## Deploy Workstation in install mode

Set the kernel option at the time of installation:
`auto url=<distribution-point-fqdn>`

## Deploy Workstation in push mode

`ANSIBLE_HOST_KEY_CHECKING=False sshpass -p password ansible-playbook -vv --ask-pass -b -i 192.168.122.230, -u ansible workstation.yml`
Regular cron procedures will be configured automatically by default.

If you have not created an ansible user:
`ANSIBLE_HOST_KEY_CHECKING=False sshpass -p password ansible-playbook -vv --ask-pass -e "ansible_become_password=password" -b -i 192.168.122.230, -u admin workstation.yml`

## Deploy workstation in pull mode
```
wget http://example.test/git/lcm/late-script.sh
sh late-script.sh
```

## Deploy administrative workstation in pull mode

Create host fact: `echo admin > /etc/ansible/facts.d/profile.fact`

```
wget http://example.test/git/lcm/late-script.sh
sh late-script.sh
```

## Deploy workstation mandatory access in pull mode

Create host fact: `echo true > /etc/ansible/facts.d/mandatory_access.fact`

```
wget http://example.test/git/lcm/late-script.sh
sh late-script.sh
```

## Deploy non-domain PC in push mode

`ansible-pull -i localhost -d /root/.ansible/pull/lcm -t mob -U https://example.test/git/lcm mobile-device.yml`

## Deploy non-domain PC in pull mode
```
wget http://example.test/git/lcm/late-script-mob.sh
sh late-script-mob.sh
```

## Demonstration of secure-boot role and workstation deploy with preseed.cfg (secure-boot/uki/tpm/cryptsetup, all data on the disk will be lost)

Please note that you will need the UKI kernel generated by the process https://github.com `debian-13-uki`.

First, check the functionality in the QEMU virtual machine. Before installation:

* Fork the repo, set root and user password hash in `assets/preseed.cfg`.
* Rebuild UKI, change UKI link.
* BIOS must be set to secure Custom mode (operating system can add certificates to the BIOS to verify system components). Note that due to updated TianoCore (OVMF) firmware behavior, you must reset the Secure Boot keys to enter Setup Mode—Secure Boot will initially appear disabled until the Linux OS enrolls the certificates and enables it automatically during deployment.
* TPM real or virtual device must be connected.
* If you are experimenting with the role in a QEMU/KVM/virt-manager environment, configure the VM boot order explicitly: first — the virtual disk, second — the CD-ROM with the Debian netinst ISO, and enable the boot menu. If the disk is empty, the firmware will automatically fall back to booting from the CD-ROM on the first boot; once the system is installed, all subsequent reboots will boot from the disk, so firmware boot-order reshuffling will not block automatic disk decryption. As a fallback workaround, you can pause the installation, lock in the boot order, and after the first reboot manually switch to booting from the virtual disk.
* Please note that the initial simple password is removed during the preseed stage, though this behavior can be changed.

Add to the installer kernel launch options:

```
auto=true priority=critical url=https://github.com/<username>/lcm/raw/main/assets/preseed.cfg
```

After three automatic reboots, you can check the SecBoot status and the PCR trust level required for automatic disk decryption:

* `bootctl status`
* `cat /run/log/systemd/tpm2-measure.log`

## Check Workstation security in push mode

For information security purpose (check only).
`ANSIBLE_HOST_KEY_CHECKING=no sshpass -p password ansible-playbook -vv --check --ask-pass -e "ansible_become_password=password" -b -i 192.168.122.230, -u admin workstation.yml`

## Get changed only tasks in push mode

`ANSIBLE_DISPLAY_OK_HOSTS=no ANSIBLE_DISPLAY_SKIPPED_HOSTS=no sshpass -p password ansible-playbook -v --ask-pass -e "ansible_become_password=password" -b -i 192.168.122.174, -u ansible workstation.yml`

## Set dist-upgrade fact

Create host fact: `echo true > /etc/ansible/facts.d/dist_upgrade.fact`

<a name="Lifecycle"></a>
# Lifecycle

## All participants

- Clone github repo (once)
`git clone git@github.com:skosachiov/lcm.git`
 or local repo (see man gitolite3)
`git clone gitolite3@ansible.si.mi:lcm`

- Change folder
`cd lcm`

- Edit git config (once)
`git config --global user.email absolon.faucher@si.mi`
`git config --global user.name "Absolon Faucher"`

- Get changes (every time)
`git pull --all`

- View various statuses
`git diff; git log; git status; git branch --all`

## Developer

- The developer needs to make sure it works on the *devel* branch
`git branch -a`
`git checkout devel`

- Make changes
`codium <git folder>` or `vim <file>.yml`

- Commit
`git commit -a -m "some fix"`

- Push changes
`git push --all origin`

## Information security auditor

- The auditor must make sure that he works in the devel branch
`git branch -a`
`git checkout devel`

- Get changes (every time)
`git pull --all`

- Examine the changes in the devel branch relative to the master branch
`git diff master..devel`

- Examine changes at the patch level, if necessary
`git log --patch | less`

- Switch to master branch
`git checkout master`

- Merge devel changes to the current branch (master)
`git merge --no-ff devel`

- Push to the git repo. After that, the tasks will be received and executed by all workstations through the ansible-pull mechanism.
`git push --all origin`
