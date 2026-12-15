.PHONY: check test planning readme
check: planning readme test

planning:
	python3 scripts/check_planning.py

readme:
	python3 scripts/check_readme.py README.md

test:
	python3 -m unittest discover -s tests/planning_check
	python3 -m unittest discover -s tests/readme_check
	python3 -m unittest discover -s tests/commit_message_check
	python3 scripts/security/test_check_conflict_markers.py
