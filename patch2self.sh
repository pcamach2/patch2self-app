#!/bin/bash

# This wrapper script runs a routine for Patch2Self denoising using Apptainer.
# Usage: patch2self.sh <path_to_input_nifti_file>

# If more than one argument is provided, display usage information and exit
if [ "$#" -ne 1 ]; then
    echo "Usage: $0 <path_to_input_nifti_file>"
    exit 1
fi

NIFTI_FILE=$1
BVAL_FILE="${NIFTI_FILE%.nii*}.bval"

apptainer run --bind "$(dirname "$NIFTI_FILE")":"$(dirname "$NIFTI_FILE")" patch2self.sif $NIFTI_FILE