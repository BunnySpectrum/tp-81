# Makefile for converting OpenSCAD files to OBJ format
#
# Usage:
#   make        - Convert all modified .scad files to .obj
#   make all    - Same as above
#   make clean  - Remove all generated files
#   make list   - List all .scad files and their status
#
# The conversion is a two-step process (handled by scad_to_obj.py):
#   1. OpenSCAD exports to 3MF (preserves colors)
#   2. trimesh converts 3MF to OBJ (with MTL for materials)
#
# OpenSCAD output is logged to tmp/openscad.log for debugging.

# Directories
MODELS_DIR := models
RENDERS_DIR := renders
SCRIPTS_DIR := scripts

# Find all .scad files and derive .obj targets
SCAD_FILES := $(wildcard $(MODELS_DIR)/*.scad)
OBJ_FILES := $(patsubst $(MODELS_DIR)/%.scad,$(RENDERS_DIR)/%.obj,$(SCAD_FILES))

# Temporary directory for intermediate 3MF files
TMP_DIR := tmp

# Default target
all: $(OBJ_FILES)

# Pattern rule: .scad -> .obj (via intermediate .3mf, handled by scad_to_obj.py)
# OpenSCAD output is logged to tmp/openscad.log
$(RENDERS_DIR)/%.obj: $(MODELS_DIR)/%.scad | $(RENDERS_DIR) $(TMP_DIR)
	@echo "Converting: $<"
	@python3 $(SCRIPTS_DIR)/scad_to_obj.py $< $@

# Create output directories
$(RENDERS_DIR):
	@mkdir -p $(RENDERS_DIR)

$(TMP_DIR):
	@mkdir -p $(TMP_DIR)

# List all .scad files and whether they need rebuilding
list:
	@echo "SCAD files in $(MODELS_DIR)/:"
	@for scad in $(SCAD_FILES); do \
		obj=$(RENDERS_DIR)/$$(basename $$scad .scad).obj; \
		if [ -f "$$obj" ] && [ "$$obj" -nt "$$scad" ]; then \
			echo "  ✓ $$(basename $$scad) (up to date)"; \
		else \
			echo "  ○ $$(basename $$scad) (needs rebuild)"; \
		fi \
	done

# Clean generated files
clean:
	rm -rf $(TMP_DIR)
	rm -f $(RENDERS_DIR)/*.obj $(RENDERS_DIR)/*.mtl

# Remove everything including the renders directory
distclean: clean
	rm -rf $(RENDERS_DIR)

# Lint and format Python code
lint:
	-ruff check --fix .
	ruff format .

# Check Python code without fixing
check:
	ruff check .

# Phony targets
.PHONY: all clean distclean list lint check

# Suppress built-in rules
.SUFFIXES:
