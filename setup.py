from setuptools import setup

setup(
    name="bayesian",
    version="0.1.7",
    author="Neville Newey",
    author_email="nn@theneweys.org",
    packages=[
        "bayesian",
        "bayesian.test",
        "bayesian.examples",
        "bayesian.examples.bbns",
        "bayesian.examples.factor_graphs",
    ],
    # license="LICENSE.txt",
    description="Bayesian Inference Engine using Factor Graphs.",
    long_description=open("README.txt").read(),
    install_requires=[],
)
