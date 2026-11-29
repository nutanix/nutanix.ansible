from __future__ import absolute_import, division, print_function

__metaclass__ = type

from ..utils import raise_api_exception  # noqa: E402


def get_restore_source(module, api_instance, ext_id):
    """
    This method will return restore source info using external ID.
    Args:
        module: Ansible module
        api_instance: DomainManagerBackupApi instance from ntnx_prism_py_client sdk
        ext_id (str): restore source info external ID
    return:
        restore_source_info (object): restore source info
    """
    try:
        return api_instance.get_restore_source_by_id(extId=ext_id).data
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching restore source info using ext_id",
        )


def get_backup_target(module, api_instance, ext_id):
    """
    This method will return backup target info using external ID.
    Args:
        module: Ansible module
        api_instance: DomainManagerBackupApi instance from ntnx_prism_py_client sdk
        ext_id (str): backup target info external ID
    return:
        backup_target_info (object): backup target info
    """
    domain_manager_ext_id = module.params.get("domain_manager_ext_id")
    try:
        return api_instance.get_backup_target_by_id(
            extId=ext_id, domainManagerExtId=domain_manager_ext_id
        ).data
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching backup target info using ext_id and domain_manager_ext_id",
        )


def get_pc_config(module, api_instance, ext_id):
    """
    This method will return pc config info using external ID.
    Args:
        module: Ansible module
        api_instance: DomainManagerBackupApi instance from ntnx_prism_py_client sdk
        ext_id (str): pc external ID
    return:
        pc_config_info (object): pc config info
    """
    try:
        return api_instance.get_domain_manager_by_id(extId=ext_id).data
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching pc config info using ext_id",
        )


def get_restore_point(
    module,
    api_instance,
    ext_id,
    restore_source_ext_id,
    restorable_domain_manager_ext_id,
):
    """
    This method will return restore point info using external ID.
    Args:
        module: Ansible module
        api_instance: DomainManagerBackupApi instance from ntnx_prism_py_client sdk
        ext_id (str): restore point info external ID
    return:
        restore_point_info (object): restore point info
    """
    try:
        return api_instance.get_restore_point_by_id(
            restoreSourceExtId=restore_source_ext_id,
            restorableDomainManagerExtId=restorable_domain_manager_ext_id,
            extId=ext_id,
        ).data
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching restore point info using ext_id",
        )


def get_category(module, api_instance, ext_id, expand=None):
    """
    This method will return category info using external ID.
    Args:
        module: Ansible module
        api_instance: CategoriesApi instance from ntnx_prism_py_client sdk
        ext_id (str): category external ID
        expand (str): optional query param to expand the response with more details
    return:
        category_info (object): category info
    """
    try:
        return api_instance.get_category_by_id(extId=ext_id, _expand=expand).data
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching category info using ext_id",
        )


def get_pc_task(
    module,
    api_instance,
    ext_id,
):
    """
    This method will return pc task info using external ID.
    Args:
        module: Ansible module
        api_instance: TasksApi instance from ntnx_prism_py_client sdk
        ext_id (str): pc task external ID
    return:
        pc_task_info (object): pc task info
    """
    try:
        return api_instance.get_task_by_id(extId=ext_id).data
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching pc task info using ext_id",
        )


def get_product(module, api_instance, ext_id, domain_manager_ext_id):
    """
    This method will return product info using external ID.
    Args:
        module: Ansible module
        api_instance: DomainManagerApi instance from ntnx_prism_py_client sdk
        ext_id (str): product external ID
        domain_manager_ext_id (str): the external identifier of the domain
            manager (Prism Central) that owns the product
    return:
        product_info (object): product info
    """
    try:
        return api_instance.get_product_by_id(
            domainManagerExtId=domain_manager_ext_id, extId=ext_id
        ).data
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching product info using ext_id",
        )


def get_batch(module, api_instance, ext_id):
    """
    Fetch a single Batch entity by external ID.

    Args:
        module: Ansible module.
        api_instance: BatchesApi instance from ntnx_prism_py_client sdk.
        ext_id (str): Batch external ID.

    Returns:
        object: The Batch entity returned by the SDK.
    """
    try:
        return api_instance.get_batch_by_id(extId=ext_id).data
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching batch info using ext_id",
        )


def get_task_job(
    module,
    api_instance,
    task_ext_id,
    ext_id,
):
    """
    Fetch a single job that belongs to a Prism Central task.

    Args:
        module: Ansible module
        api_instance: TasksApi instance from ntnx_prism_py_client sdk
        task_ext_id (str): external ID of the parent task
        ext_id (str): external ID of the job to fetch
    return:
        task_job_info (object): task job info
    """
    try:
        return api_instance.get_task_job_by_id(taskExtId=task_ext_id, extId=ext_id).data
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching task job info using task_ext_id and ext_id",
        )


def get_registration(module, api_instance, domain_manager_ext_id, ext_id):
    """
    This method will return the details of a single registration for the
    given domain manager (Prism Central) using the registration external ID.
    Args:
        module: Ansible module
        api_instance: RegistrationApi instance from ntnx_prism_py_client sdk
        domain_manager_ext_id (str): external ID of the domain manager (PC)
        ext_id (str): external ID of the registration
    return:
        registration (object): registration object
    """
    try:
        return api_instance.get_registration_by_id(
            domainManagerExtId=domain_manager_ext_id, extId=ext_id
        ).data
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching registration info using ext_id and domain_manager_ext_id",
        )


def get_smtp_server(module, api_instance, domain_manager_ext_id, ext_id):
    """
    This method will return SMTP server info using external ID.
    Args:
        module: Ansible module
        api_instance: SmtpServerApi instance from ntnx_prism_py_client sdk
        domain_manager_ext_id (str): domain manager external ID
        ext_id (str): SMTP server external ID
    return:
        smtp_server_info (object): SMTP server info
    """
    try:
        return api_instance.get_smtp_server_by_id(
            domainManagerExtId=domain_manager_ext_id, extId=ext_id
        ).data
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching SMTP server info using ext_id",
        )


def get_infra_domain(module, api_instance, ext_id):
    """
    This method will return infra domain info using external ID.
    Args:
        module: Ansible module
        api_instance: InfraDomainApi instance from ntnx_prism_py_client sdk
        ext_id (str): infra domain external ID
    return:
        infra_domain_info (object): infra domain info
    """
    try:
        return api_instance.get_infra_domain_by_id(extId=ext_id).data
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching infra domain info using ext_id",
        )


def get_connected_domain_manager(module, api_instance, ext_id):
    """
    This method will return connected domain manager info using external ID.
    Args:
        module: Ansible module
        api_instance: DomainManagerApi instance from ntnx_prism_py_client sdk
        ext_id (str): connected domain manager external ID
    return:
        connected_domain_manager_info (object): connected domain manager info
    """
    try:
        return api_instance.get_connected_domain_manager_by_id(extId=ext_id).data
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching connected domain manager info using ext_id",
        )


def get_domain_manager_size_config(module, api_instance):
    """
    This method will return domain manager size config info.
    Args:
        module: Ansible module
        api_instance: DomainManagerApi instance from ntnx_prism_py_client sdk
    return:
        domain_manager_size_config (object): domain manager size config info
    """
    try:
        return api_instance.get_domain_manager_size_config().data
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching domain manager size config info",
        )


def get_domain_manager_protection_plan(module, api_instance, ext_id):
    """
    This method will return domain manager protection plan info using external ID.
    Args:
        module: Ansible module
        api_instance: DomainManagerProtectionPlanApi instance from ntnx_prism_py_client sdk
        ext_id (str): domain manager protection plan external ID
    return:
        domain_manager_protection_plan_info (object): domain manager protection plan info
    """
    try:
        return api_instance.get_domain_manager_protection_plan_by_id(extId=ext_id).data
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching domain manager protection plan info using ext_id",
        )
