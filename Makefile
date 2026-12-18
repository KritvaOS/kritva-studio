.PHONY: check test planning readme status commit-format
check: planning status readme test

planning:
	python3 scripts/check_planning.py

status:
	python3 scripts/check_status.py status

# Commit format of the commits on this branch (CI runs it on every pull request).
COMMIT_RANGE ?= origin/main..HEAD
commit-format:
	python3 scripts/security/check_commit_format.py --range $(COMMIT_RANGE)

readme:
	python3 scripts/check_readme.py README.md

test:
	python3 -m unittest discover -s tests/planning_check
	python3 -m unittest discover -s tests/status_check
	python3 -m unittest discover -s tests/commit_format_check
	python3 -m unittest discover -s tests/readme_check
	python3 -m unittest discover -s tests/commit_message_check
	python3 scripts/security/test_check_conflict_markers.py
	python3 scripts/security/test_check_action_pins.py
