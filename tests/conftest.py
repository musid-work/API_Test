import logging
import pytest


def pre_test():
    logging.info("Before test-------")


def post_test():
    logging.info("After test-------")


@pytest.fixture(scope="session", autouse=True)
def pre_post_test():

    pre_test()

    yield

    post_test()