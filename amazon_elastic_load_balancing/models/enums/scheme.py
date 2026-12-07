from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Scheme(str, Enum):
    """The nodes of an Internet-facing load balancer have public IP addresses. The DNS name of an Internet-facing load
    balancer is publicly resolvable to the public IP addresses of the nodes. Therefore, Internet-facing load balancers
    can route requests from clients over the internet. The nodes of an internal load balancer have only private IP
    addresses. The DNS name of an internal load balancer is publicly resolvable to the private IP addresses of the
    nodes. Therefore, internal load balancers can route requests only from clients with access to the VPC for the load
    balancer. The default is an Internet"""

    INTERNET_FACING = "internet-facing"
    INTERNAL = "internal"

    __str__ = str.__str__


SchemeOrStr: TypeAlias = Annotated[Scheme | str, open_enum_validator(Scheme)]
