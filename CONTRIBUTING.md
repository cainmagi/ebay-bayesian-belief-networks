# Pythonic Bayesian Belief Network Framework

This short readme file explains the modifications comapred to the original version:

1. **Code style migration**: The original project was designed for Python 2.x and out-of-date packages. This version has been re-aligned to Python 3.10+.

2. **Developer's Docker image**: Support a docker image environment. Run the following commands to use it:
   ```sh
   docker compose build  # Build image.
   docker compose up  # Run the container.
   docker compose down  # Remove the container resources.
   ```

3. **Modern project configurations**: Support modern configurations tools such as `setuptools`, `build`, `black`, `flake8`, and a VSCode workspace file.
   
4. **Corrected tests**: Fix the errors existing in the test codes.

To develop the package, after launching the `docker compose up`, use the following commands to start a simple test:

```sh
cd /workdir
python -m pip install -e .
python -m pytest
```

To build and test the document, run

```sh
cd /workdir/docs/tutorial
make clean
make html
python -m http.server -d _build/html -p 8000
```
