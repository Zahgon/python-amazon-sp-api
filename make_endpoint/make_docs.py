import os
import re

dirs = [
    'application_integrations'
]


def to_class_name(s):
    pass


def get_endpoint_link(s):
    pass


def get_endpoint_file_template(s):
    pass


def append_to_links(link):
    pass


def create_endpoint_file(file_contents, endpoint):
    pass


if __name__ == '__main__':
    for endpoint in dirs:
        append_to_links(get_endpoint_link(endpoint))
        create_endpoint_file(get_endpoint_file_template(endpoint), endpoint)
