# Copyright: (c) 2025, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)
from __future__ import absolute_import, division, print_function

__metaclass__ = type

import traceback
from copy import deepcopy

SDK_IMP_ERROR = None
try:
    import ntnx_objects_py_client as objects_sdk  # noqa: E402
except ImportError:

    from ...sdk_mock import mock_sdk as objects_sdk  # noqa: E402

    SDK_IMP_ERROR = traceback.format_exc()


class ObjectsSpecs:
    """Module specs related to object stores"""

    ipv4_spec = dict(
        value=dict(type="str", required=True),
        prefix_length=dict(type="int", default=32),
    )

    ipv6_spec = dict(
        value=dict(type="str", required=True),
        prefix_length=dict(type="int", default=128),
    )

    ip_address_spec = dict(
        ipv4=dict(type="dict", options=ipv4_spec, obj=objects_sdk.IPv4Address),
        ipv6=dict(type="dict", options=ipv6_spec, obj=objects_sdk.IPv6Address),
    )

    ipv4_pool_spec = dict(
        start_ip=dict(type="dict", options=ipv4_spec, obj=objects_sdk.IPv4Address),
        end_ip=dict(type="dict", options=ipv4_spec, obj=objects_sdk.IPv4Address),
    )
    ipv6_pool_spec = dict(
        start_ip=dict(type="dict", options=ipv6_spec, obj=objects_sdk.IPv6Address),
        end_ip=dict(type="dict", options=ipv6_spec, obj=objects_sdk.IPv6Address),
    )

    ipv4_subnet_spec = dict(
        ip=dict(type="dict", options=ipv4_spec, obj=objects_sdk.IPv4Address),
        prefix_length=dict(type="int"),
    )
    ipv6_subnet_spec = dict(
        ip=dict(type="dict", options=ipv6_spec, obj=objects_sdk.IPv6Address),
        prefix_length=dict(type="int"),
    )

    # networking.v4.config.IPv4Config / IPv6Config (IPConfig)
    ipv4_config_spec = dict(
        ip_subnet=dict(
            type="dict", options=ipv4_subnet_spec, obj=objects_sdk.IPv4Subnet
        ),
        default_gateway_ip=dict(
            type="dict", options=ipv4_spec, obj=objects_sdk.IPv4Address
        ),
        dhcp_server_address=dict(
            type="dict", options=ipv4_spec, obj=objects_sdk.IPv4Address
        ),
        pool_list=dict(
            type="list",
            elements="dict",
            options=ipv4_pool_spec,
            obj=objects_sdk.IPv4Pool,
        ),
    )
    ipv6_config_spec = dict(
        ip_subnet=dict(
            type="dict", options=ipv6_subnet_spec, obj=objects_sdk.IPv6Subnet
        ),
        default_gateway_ip=dict(
            type="dict", options=ipv6_spec, obj=objects_sdk.IPv6Address
        ),
        dhcp_server_address=dict(
            type="dict", options=ipv6_spec, obj=objects_sdk.IPv6Address
        ),
        pool_list=dict(
            type="list",
            elements="dict",
            options=ipv6_pool_spec,
            obj=objects_sdk.IPv6Pool,
        ),
    )
    ip_config_spec = dict(
        ipv4=dict(type="dict", options=ipv4_config_spec, obj=objects_sdk.IPv4Config),
        ipv6=dict(type="dict", options=ipv6_config_spec, obj=objects_sdk.IPv6Config),
    )

    vf_config_spec = dict(
        nic_profile_ext_id=dict(type="str"),
        vlan_id=dict(type="int"),
        is_rdma_enabled=dict(type="bool"),
        rdma_dscp=dict(type="int"),
        backup_nic_profile_ext_id=dict(type="str"),
    )

    metadata_spec = dict(
        owner_reference_id=dict(type="str"),
        project_reference_id=dict(type="str"),
        category_ids=dict(type="list", elements="str"),
    )

    object_store_spec = dict(
        metadata=dict(type="dict", options=metadata_spec, obj=objects_sdk.Metadata),
        name=dict(type="str"),
        description=dict(type="str"),
        deployment_version=dict(type="str"),
        domain=dict(type="str"),
        region=dict(type="str"),
        num_worker_nodes=dict(type="int"),
        cluster_ext_id=dict(type="str"),
        storage_network_reference=dict(type="str"),
        infra_network_reference=dict(type="str"),
        storage_network_vf_config=dict(
            type="dict", options=vf_config_spec, obj=objects_sdk.VfConfig
        ),
        storage_network_config=dict(
            type="dict",
            options=ip_config_spec,
            obj=objects_sdk.IPConfig,
        ),
        storage_network_ips=dict(
            type="list",
            elements="dict",
            options=ip_address_spec,
            obj=objects_sdk.IPAddress,
        ),
        storage_network_vip=dict(
            type="dict",
            options=ip_address_spec,
            obj=objects_sdk.IPAddress,
        ),
        storage_network_dns_ip=dict(
            type="dict",
            options=ip_address_spec,
            obj=objects_sdk.IPAddress,
        ),
        public_network_reference=dict(type="str"),
        public_network_vf_config=dict(
            type="dict", options=vf_config_spec, obj=objects_sdk.VfConfig
        ),
        public_network_config=dict(
            type="dict",
            options=ip_config_spec,
            obj=objects_sdk.IPConfig,
        ),
        public_network_ips=dict(
            type="list",
            elements="dict",
            options=ip_address_spec,
            obj=objects_sdk.IPAddress,
        ),
        management_network_reference=dict(type="str"),
        vip=dict(
            type="dict",
            options=ip_address_spec,
            obj=objects_sdk.IPAddress,
        ),
        dns_ip=dict(
            type="dict",
            options=ip_address_spec,
            obj=objects_sdk.IPAddress,
        ),
        total_capacity_gi_b=dict(type="int"),
        is_high_perf_config_enabled=dict(type="bool"),
        should_use_max_lb_for_hybrid_cluster=dict(type="bool"),
    )

    @classmethod
    def get_object_store_spec(cls):
        return deepcopy(cls.object_store_spec)
