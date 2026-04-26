PYTHON=python3
PIP=pip3

PYDOC=pydoc3
PYTEST=unittest

FOLDER_SRC=src
APP_ENTRYPOINT=$(FOLDER_SRC)/main.py

help: ## Prints these help pages
	$(info Commands available:)
	$(info )
	@grep '^[[:alnum:]_-]*:.* ##' $(MAKEFILE_LIST) \
		| sort | awk 'BEGIN {FS=":.* ## "}; {printf "%-25s %s\n", $$1, $$2};'

run: ## Run the code
	@$(PYTHON) $(APP_ENTRYPOINT)

test: ## Run tests in the tests/ folder.
	$(PYTHON) -m $(PYTEST) -t . -s tests/ -v

testreport: ## Run tests and output HTML report in the reports/ folder.
	$(PYTHON) ./run_tests.py

doc: ## Output pdoc HTML code documentation into folder docs/
	rm -rf ./docs
	pdoc $(FOLDER_SRC)/ -o docs --docformat google

clean: ## Remove all automatically generated files and folders
	rm -rf docs/
	rm -rf reports/
	rm -rf .pytest_cache
	rm -rf __pycache__

