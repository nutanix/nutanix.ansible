# -*- coding: utf-8 -*-

# Copyright: (c) 2021 [Balu George, Prem Karat]
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
    name: ntnx_prism_vm_inventory
    short_description: Get a list of Nutanix VMs for ansible dynamic inventory.
    description:
        - Get a list of Nutanix VMs for ansible dynamic inventory.
        - >
          C(ansible_host) is set to the first IP address reported for the VM's NICs.
        - >
          Hosts with more than one IP address also get a C(vm_ip_addresses) variable listing all of
          them, so a usable address can be selected with C(compose). It is not set when the VM has
          a single address or none, since C(ansible_host) already covers that case.
    version_added: "1.0.0"
    notes:
        - User needs to have API View access for resources for this inventory module to work.
    author:
        - "Balu George (@balugeorge)"
        - "Prem Karat (@premkarat)"
    requirements:
        - "json"
        - "tempfile"
    options:
        plugin:
            description: Name of the plugin
            required: true
            choices: ['ntnx_prism_vm_inventory', 'nutanix.ncp.ntnx_prism_vm_inventory']
        nutanix_hostname:
            description:
                - Prism central hostname or IP address
                - If not provided, values will be taken from environment variables NUTANIX_HOSTNAME or NUTANIX_HOST
                - If both are set, NUTANIX_HOSTNAME is preferred over NUTANIX_HOST
            required: false
            type: str
            env:
                - name: NUTANIX_HOSTNAME
                - name: NUTANIX_HOST
        nutanix_username:
            description:
                - Prism central username
                - If not provided, values will be taken from environment variable NUTANIX_USERNAME
            required: false
            type: str
            env:
                - name: NUTANIX_USERNAME
        nutanix_password:
            description:
                - Prism central password
                - If not provided, values will be taken from environment variable NUTANIX_PASSWORD
            required: false
            type: str
            env:
                - name: NUTANIX_PASSWORD
        nutanix_port:
            description:
                - Prism central port
                - If not provided, values will be taken from environment variable NUTANIX_PORT
            required: false
            default: "9440"
            type: str
            env:
                - name: NUTANIX_PORT
        nutanix_api_key:
            description:
                - Prism central API key
                - If not provided, values will be taken from environment variable NUTANIX_API_KEY
            required: false
            type: str
            env:
                - name: NUTANIX_API_KEY
        fetch_all_vms:
            description:
                - Set to C(True) to fetch all VMs
                - Set to C(False) to fetch specified number of VMs based on offset and length
                - If set to C(True), offset and length will be ignored
                - By default, this is set to C(False)
        custom_ansible_host:
            description:
                - Optional expression to construct the ansible_host for a VM instead of VM IP.
                - If provided, it will override ansible_host value with resolved value of the expression.
                - If not provided, ansible_host value will be set to VM IP as default.
            required: false
            type: dict
            suboptions:
                expr:
                    description:
                        - "Expression to construct the ansible_host for a VM."
                        - "The expression can use the following variables:"
                        - "vm_name (VM Name)"
                        - "cluster (Cluster Name)"
                        - "cluster_uuid (Cluster UUID)"
                        - "vm_uuid (VM UUID)"
                        - "vm_description (VM Description)"
                        - "Suppose we have a VM with name VM_123 and cluster name Cluster_456"
                        - >
                          "Then the expression {vm_name}.nutanix1.{cluster}.nutanix2.com will be resolved to
                          VM_123.nutanix1.Cluster_456.nutanix2.com as ansible_host"
                    type: str
        data:
            description:
                - Pagination support for listing VMs
                - Default length(number of records to retrieve) has been set to 500
            default: {"offset": 0, "length": 500}
            type: dict
        validate_certs:
            description:
                - Set value to C(False) to skip validation for self signed certificates
                - This is not recommended for production setup
                - If not provided, values will be taken from environment variables VALIDATE_CERTS or NUTANIX_VALIDATE_CERTS
                - If both are set, VALIDATE_CERTS is preferred over NUTANIX_VALIDATE_CERTS
            default: True
            type: boolean
            env:
                - name: VALIDATE_CERTS
                - name: NUTANIX_VALIDATE_CERTS
        filters:
            description:
                - A list of Jinja2 expressions used to filter the inventory
                - All expressions are combined using an AND operation—each item must match every filter to be included.
            default: []
            elements: str
            type: list
        hostnames:
            description:
                - A list of Jinja2 expressions used to determine the inventory hostname.
                - Each expression is evaluated in order against the host variables
                  (name, uuid, cluster, cluster_uuid, ansible_host, description, and any
                  VM resource attributes).
                - The first expression that produces a non-empty value is used as the hostname.
                - If the list is empty or all expressions fail, the VM name is used as fallback.
            default: []
            elements: str
            type: list
    extends_documentation_fragment:
        - constructed
        - nutanix.ncp.ntnx_logger
"""
Examples = r"""
Example 1: sample inventory file without using custom_ansible_host
if nutanix_hostname, nutanix_username, nutanix_password are not set, values will be taken from environment variables
inventory file starts from here
plugin: nutanix.ncp.ntnx_prism_vm_inventory
validate_certs: true  # set to false for clusters using a self-signed certificate
data: { offset: 0, length: 20 }
fetch_all_vms: false
groups:
  group_1: "'integration' in name"
  group_2: "'auto' in name"
  group_3: "'integration' not in name and 'auto' not in name"
keyed_groups:
  - prefix: host
    separator: "_"
    key: ansible_host

Example 2: sample inventory file with using custom_ansible_host
if nutanix_hostname, nutanix_username, nutanix_password are not set, values will be taken from environment variables
inventory file starts from here
plugin: nutanix.ncp.ntnx_prism_vm_inventory
validate_certs: true  # set to false for clusters using a self-signed certificate
data: { offset: 0, length: 20 }
fetch_all_vms: false
groups:
  group_1: "'integration' in name"
  group_2: "'auto' in name"
  group_3: "'integration' not in name and 'auto' not in name"
keyed_groups:
  - prefix: host
    separator: "_"
    key: ansible_host
custom_ansible_host:
  expr: "{vm_name}.nutanix1.{cluster}.nutanix2.{cluster_uuid}.nutanix3.{vm_uuid}.nutanix4.com"

Example 3: using compose with vm_ip_addresses to pick a specific IP of a multi homed VM
vm_ip_addresses is only set when the VM reports more than one IP address, so
default() falls back to the single address already in ansible_host, and
select('string') drops it when the VM has no IP at all
inventory file starts from here
plugin: nutanix.ncp.ntnx_prism_vm_inventory
validate_certs: true  # set to false for clusters using a self-signed certificate
data: { offset: 0, length: 20 }
compose:
  # only the address in the 169.254.0.0/16 (APIPA) range
  # VMs without such an address are left without the variable rather than with an
  # empty one, which relies on the default strict: false
  vm_apipa_ip: >-
    vm_ip_addresses | default([ansible_host], true) | select('string')
    | select('match', '169\.254\.') | first
  # connect over the first address that is not an APIPA one
  ansible_host: >-
    (vm_ip_addresses | default([ansible_host], true) | select('string')
     | reject('match', '169\.254\.') | first) | default(ansible_host, true)
"""

import json  # noqa: E402
import os  # noqa: E402
import re  # noqa: E402
import tempfile  # noqa: E402

from ansible.errors import AnsibleError  # noqa: E402
from ansible.plugins.inventory import BaseInventoryPlugin, Constructable  # noqa: E402

from ..module_utils.v3.prism import vms  # noqa: E402
from ..plugin_utils.inventory_utils import get_hostname  # noqa: E402


class Mock_Module:
    def __init__(
        self,
        host,
        port,
        username,
        password,
        validate_certs=False,
        fetch_all_vms=False,
        custom_ansible_host=None,
        nutanix_debug=False,
        nutanix_log_file=None,
        nutanix_api_key=None,
    ):
        self.tmpdir = tempfile.gettempdir()
        self.params = {
            "nutanix_host": host,
            "nutanix_port": port,
            "nutanix_username": username,
            "nutanix_password": password,
            "validate_certs": validate_certs,
            "fetch_all_vms": fetch_all_vms,
            "custom_ansible_host": custom_ansible_host,
            "load_params_without_defaults": False,
            "nutanix_debug": nutanix_debug,
            "nutanix_log_file": nutanix_log_file,
            "nutanix_api_key": nutanix_api_key,
        }

    def jsonify(self, data):
        return json.dumps(data)

    def fail_json(self, msg, **kwargs):
        """Fail with a message"""
        kwargs["failed"] = True
        kwargs["msg"] = msg
        print("\n%s" % self.jsonify(kwargs))
        raise AnsibleError(self.jsonify(kwargs))


class InventoryModule(BaseInventoryPlugin, Constructable):
    """Nutanix VM dynamic invetory module for ansible"""

    NAME = "nutanix.ncp.ntnx_prism_vm_inventory"

    def verify_file(self, path):
        """Verify inventory configuration file"""
        if not super().verify_file(path):
            return False

        inventory_file_fmts = (
            "nutanix.yaml",
            "nutanix.yml",
            "nutanix_host_inventory.yaml",
            "nutanix_host_inventory.yml",
        )
        return path.endswith(inventory_file_fmts)

    def _build_host_vars(self, entity, strict=False):
        """
        Build a dictionary of host variables from the raw entity.
        """
        status = entity.get("status") or {}
        metadata = entity.get("metadata") or {}
        cluster_ref = status.get("cluster_reference") or {}
        cluster = cluster_ref.get("name")
        cluster_uuid = cluster_ref.get("uuid")
        vm_name = status.get("name")
        vm_description = status.get("description")
        vm_uuid = metadata.get("uuid")
        vm_ip = None

        vm_ip_addresses = []
        vm_resources = (status.get("resources") or {}).copy()
        for nics in vm_resources.get("nic_list", []):
            if nics.get("nic_type") == "NORMAL_NIC":
                for endpoint in nics.get("ip_endpoint_list", []):
                    if endpoint.get("type") in ["ASSIGNED", "LEARNED"]:
                        ip = endpoint.get("ip")
                        if ip and ip not in vm_ip_addresses:
                            vm_ip_addresses.append(ip)
                        if not vm_ip:
                            vm_ip = ip

        if getattr(self, "custom_ansible_host", None) and self.custom_ansible_host.get(
            "expr"
        ):
            lookup = {
                "cluster": cluster,
                "cluster_uuid": cluster_uuid,
                "vm_name": vm_name,
                "vm_description": vm_description,
                "vm_uuid": vm_uuid,
            }

            try:
                vm_ip = re.sub(
                    r"\{([^}]+)\}",
                    self.get_replacement_function(lookup),
                    self.custom_ansible_host.get("expr"),
                )
            except Exception as e:
                if strict:
                    raise AnsibleError(
                        "Error formatting ansible_host expression for VM {vm_name}. with uuid {vm_uuid}: {e}".format(
                            vm_name=vm_name, vm_uuid=vm_uuid, e=str(e)
                        )
                    )

        # Remove unwanted keys.
        for key in [
            "disk_list",
            "vnuma_config",
            "nic_list",
            "power_state_mechanism",
            "host_reference",
            "serial_port_list",
            "gpu_list",
            "storage_config",
            "boot_config",
            "guest_customization",
        ]:
            vm_resources.pop(key, None)

        host_vars = {
            "ansible_host": vm_ip,
            "uuid": vm_uuid,
            "name": vm_name,
            "cluster": cluster,
            "cluster_uuid": cluster_uuid,
            "description": vm_description,
        }

        # Only expose the full list when there is more than one address, as
        # ansible_host already carries the single address case.
        if len(vm_ip_addresses) > 1:
            host_vars["vm_ip_addresses"] = vm_ip_addresses

        host_vars.update(vm_resources)

        # Incorporate ntnx_categories if available.
        host_vars["ntnx_categories"] = {}
        host_vars["ntnx_categories_mapping"] = {}

        # Only supports showing one value for a key
        if metadata.get("categories"):
            host_vars["ntnx_categories"] = metadata["categories"]

        # for category keys having multiple values
        if metadata.get("categories_mapping"):
            host_vars["ntnx_categories_mapping"] = metadata["categories_mapping"]

        return host_vars

    def _should_add_host(self, host_vars, entity, host_filters, strict):
        """
        Evaluate filter expressions against host_vars and raw entity data.
        Returns True if the host should be added, False otherwise.
        """
        if not host_filters:
            return True

        # Merge entity data with host_vars so filters can access any field
        # host_vars takes precedence over entity fields
        filter_vars = {}
        filter_vars.update(entity.get("status") or {})
        filter_vars.update(entity.get("metadata") or {})
        filter_vars.update(entity.get("spec") or {})
        filter_vars.update(host_vars)

        for host_filter in host_filters:
            try:
                if not self._compose(host_filter, filter_vars):
                    return False
            except Exception as e:
                if strict:
                    raise AnsibleError(
                        "Could not evaluate filter '%s' - %s" % (host_filter, str(e))
                    )
                return False
        return True

    def parse(self, inventory, loader, path, cache=True):
        super().parse(inventory, loader, path, cache=cache)
        self._read_config_data(path)

        self.nutanix_hostname = (
            self.get_option("nutanix_hostname")
            or os.environ.get("NUTANIX_HOSTNAME")
            or os.environ.get("NUTANIX_HOST")
        )
        self.nutanix_username = self.get_option("nutanix_username") or os.environ.get(
            "NUTANIX_USERNAME"
        )
        self.nutanix_password = self.get_option("nutanix_password") or os.environ.get(
            "NUTANIX_PASSWORD"
        )
        self.nutanix_port = self.get_option("nutanix_port") or os.environ.get(
            "NUTANIX_PORT", "9440"
        )
        self.nutanix_api_key = self.get_option("nutanix_api_key") or os.environ.get(
            "NUTANIX_API_KEY"
        )
        # Validate required parameters
        if not self.nutanix_hostname:
            raise AnsibleError(
                "nutanix_host must be provided either in inventory file or as NUTANIX_HOSTNAME environment variable or NUTANIX_HOST environment variable"
            )
        if (
            not self.nutanix_username or not self.nutanix_password
        ) and not self.nutanix_api_key:
            raise AnsibleError(
                "Either nutanix_username and nutanix_password or nutanix_api_key is required"
            )
        self.data = self.get_option("data")
        self.validate_certs = (
            self.get_option("validate_certs")
            or os.environ.get(
                "VALIDATE_CERTS",
                os.environ.get("NUTANIX_VALIDATE_CERTS", "false"),
            ).lower()
            == "true"
        )
        self.fetch_all_vms = self.get_option("fetch_all_vms")
        self.custom_ansible_host = self.get_option("custom_ansible_host")
        self.nutanix_debug = (
            self.get_option("nutanix_debug")
            or os.environ.get("NUTANIX_DEBUG", "false").lower() == "true"
        )
        self.nutanix_log_file = self.get_option("nutanix_log_file") or os.environ.get(
            "NUTANIX_LOG_FILE"
        )
        # Determines if composed variables or groups using nonexistent variables is an error
        strict = self.get_option("strict")
        host_filters = self.get_option("filters")
        hostnames = self.get_option("hostnames")

        module = Mock_Module(
            self.nutanix_hostname,
            self.nutanix_port,
            self.nutanix_username,
            self.nutanix_password,
            self.validate_certs,
            self.fetch_all_vms,
            self.custom_ansible_host,
            self.nutanix_debug,
            self.nutanix_log_file,
            self.nutanix_api_key,
        )
        vm = vms.VM(module)
        self.data["offset"] = self.data.get("offset", 0)
        resp = vm.list(data=self.data, fetch_all_vms=self.fetch_all_vms)
        for entity in resp.get("entities", []):
            host_vars = self._build_host_vars(entity, strict=strict)

            if not self._should_add_host(host_vars, entity, host_filters, strict):
                continue

            # Add host to inventory.
            vm_name = host_vars.get("name")
            cluster = host_vars.get("cluster")
            vm_ip = host_vars.get("ansible_host")
            vm_uuid = host_vars.get("uuid")

            hostname = get_hostname(
                self._compose, host_vars, hostnames, vm_name, strict=strict
            )

            if cluster:
                cluster = self.inventory.add_group(cluster)
                self.inventory.add_child("all", cluster)
            if hostname:
                self.inventory.add_host(hostname, group=cluster)
                self.inventory.set_variable(hostname, "ansible_host", vm_ip)
                self.inventory.set_variable(hostname, "uuid", vm_uuid)
                self.inventory.set_variable(hostname, "name", vm_name)
                for key, value in host_vars.items():
                    self.inventory.set_variable(hostname, key, value)

            metadata = entity.get("metadata") or {}
            project_reference = metadata.get("project_reference") or {}
            self.inventory.set_variable(
                hostname,
                "project_reference",
                project_reference,
            )

            self._set_composite_vars(
                self.get_option("compose"),
                host_vars,
                hostname,
                strict=strict,
            )
            self._add_host_to_composed_groups(
                self.get_option("groups"),
                host_vars,
                hostname,
                strict=strict,
            )
            self._add_host_to_keyed_groups(
                self.get_option("keyed_groups"),
                host_vars,
                hostname,
                strict=strict,
            )

    def get_replacement_function(self, lookup):

        def repl(match):
            val_key = match.group(1).strip()
            val = lookup.get(val_key, "")
            if val_key not in lookup:
                allowed_vars = ", ".join(f"'{k}'" for k in lookup.keys())
                raise Exception(
                    "Variable '{val_key}' not found when formatting ansible_host expression. ".format(
                        val_key=val_key
                    )
                    + "Please use one of the following allowed variables: {allowed_vars}.".format(
                        allowed_vars=allowed_vars
                    )
                )
            elif val is None or val == "":
                raise Exception(
                    "Variable '{val_key}' is not defined or empty".format(
                        val_key=val_key
                    )
                )
            return val

        return repl
