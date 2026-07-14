.PHONY: demo test

demo:
	PYTHONPATH=src python3 -m security_intel_advisor demo

test:
	PYTHONPATH=src python3 -m unittest discover -s tests -v
