from pathlib import Path
import nibabel as nib
import argparse

#!/usr/bin/env python3
"""
generate_bval_file.py

Contains a function to create a dummy .bval file for a NIfTI image.
"""


def create_dummy_bval(nifti_path):
    """
    Read the number of volumes in nifti_path and create a .bval file
    with the same basename and a single row containing '0 ' repeated
    once per volume.

    Parameters
    - nifti_path: str or Path to a .nii or .nii.gz file

    Returns
    - str path to the created .bval file
    """


    nifti_path = Path(nifti_path)
    if not nifti_path.exists():
        raise FileNotFoundError(f"NIfTI file not found: {nifti_path}")

    img = nib.load(str(nifti_path))
    shape = img.shape
    volumes = shape[3] if len(shape) >= 4 else 1

    # Build .bval path: replace .nii.gz or .nii with .bval
    name = nifti_path.name
    if name.endswith(".nii.gz"):
        bval_name = name[:-7] + ".bval"
        bval_path = nifti_path.with_name(bval_name)
    elif nifti_path.suffix == ".nii":
        bval_path = nifti_path.with_name(nifti_path.stem + ".bval")
    else:
        bval_path = nifti_path.with_suffix(".bval")

    with open(bval_path, "w") as fh:
        # single row with "0 " repeated for each volume (keeps trailing space)
        fh.write("0 " * volumes)

    return str(bval_path)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Create dummy .bval for a NIfTI file.")
    p.add_argument("--nifti", required=True, help="Input .nii or .nii.gz file")
    args = p.parse_args()
    if not Path(args.nifti).exists():
        raise FileNotFoundError(f"NIfTI file not found: {args.nifti}")
    out = create_dummy_bval(args.nifti)
    print(out)