#!/bin/bash

# This script generates a .bval file for a given NIfTI file using a Python script if the .bval file does not already exist.
# The NIfTI file and the corresponding .bval file are then used for Patch2Self denoising in DIPY with default parameters.
# Usage: denoise.sh <path_to_input_nifti_file>

# If more than one argument is provided, display usage information and exit
if [ "$#" -ne 1 ]; then
    echo "Usage: $0 <path_to_input_nifti_file>"
    exit 1
fi

NIFTI_FILE=$1
BVAL_FILE="${NIFTI_FILE%.nii*}.bval"
if [ ! -f "$BVAL_FILE" ]; then
    echo ".bval file not found. Generating .bval file for $NIFTI_FILE"
    python3 /opt/generate_bval_file.py --nifti "$NIFTI_FILE"
else
    echo ".bval file already exists: $BVAL_FILE"
fi

echo "Proceeding with Patch2Self denoising using DIPY..."
dipy_denoise_patch2self --out_denoised "${NIFTI_FILE%.nii*}_denoised.nii.gz" "$NIFTI_FILE" "$BVAL_FILE"