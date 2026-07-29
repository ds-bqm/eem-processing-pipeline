# EEM Processing Pipeline

A Python pipeline for batch processing fluorescence excitation–emission matrices (EEMs) exported from an Agilent spectrofluorometer.

The program converts instrument-generated CSV files into intensity matrices compatible with the MATLAB MVC2 toolbox.

## Project Context

This project was developed as part of the undergraduate thesis:

> **Optimization of Xanthohumol Determination in Commercial Beer Samples Using Solid-Surface Fluorescence Spectroscopy**

The analytical workflow includes fluorescence measurements of:

- Xanthohumol calibration standards.
- Commercial beer samples.

Each fluorescence measurement produces an excitation–emission matrix that must be processed before chemometric analysis using MVC2 in MATLAB.

## Problem

The original preprocessing workflow used a MATLAB routine provided by the thesis supervisor.

Each CSV file had to be processed individually. After processing all measurements, the corresponding filenames had to be written manually into a `calfiles.txt` file before loading the dataset into MVC2.

For calibration datasets containing dozens of measurements, this required hours of repetitive work and increased the possibility of filename or transcription errors.

## Solution

This Python pipeline automates the complete batch-preprocessing stage.

It:

- Finds every CSV file inside the input folder.
- Sorts filenames in natural numerical order.
- Reads the numerical section of each CSV file.
- Removes empty trailing columns created during CSV export.
- Detects missing or non-numeric values.
- Extracts the fluorescence intensity columns.
- Generates one text matrix for each measurement.
- Creates the `calfiles.txt` file required by the MATLAB workflow.
- Reports errors without stopping the processing of the remaining files.

## Workflow

```text
Agilent spectrofluorometer
            ↓
Instrument-generated CSV files
            ↓
Python batch preprocessing
            ↓
Intensity matrices
            ↓
calfiles.txt
            ↓
MATLAB MVC2 toolbox
            ↓
U-PLS/RBL chemometric analysis
```

The current version automates the preprocessing stage. It does not yet perform U-PLS/RBL modeling.

## Processing Logic

The Python implementation reproduces the column-selection behavior of the original MATLAB routine.

### Original MATLAB routine

```matlab
B = importdata('11.csv', ',', 2);
data = B.data;

[m,n] = size(data);

M = 2:2:n;
datos = data(:,M);

save cal11.txt datos -ascii
```

### NumPy equivalent

```python
datos = data[:, 1::2]
```

MATLAB starts counting columns from 1, while Python starts counting from 0.

Therefore:

```text
MATLAB columns: 2, 4, 6, 8, ...
Python indices: 1, 3, 5, 7, ...
```

## Input Files

Place the instrument-generated CSV files inside the `Mediciones` folder.

Example:

```text
Mediciones/
├── 1.csv
├── 2.csv
├── 3.csv
└── 11.csv
```

The current implementation assumes that:

- The files use commas as separators.
- The first two rows contain instrument headers.
- Numerical data begin on the third row.
- Columns alternate between wavelength and fluorescence intensity.
- Files follow the export structure used by the tested Agilent instrument.

## Output Files

For every input CSV file, the program creates one intensity matrix inside the `Procesados` folder.

Example:

```text
1.csv  → cal1.txt
2.csv  → cal2.txt
3.csv  → cal3.txt
```

The program also creates:

```text
Procesados/calfiles.txt
```

Example contents:

```text
cal1.txt
cal2.txt
cal3.txt
```

This file can be used to load the processed dataset into the MATLAB MVC2 toolbox.

## Project Structure

```text
eem-processing-pipeline/
│
├── process_eem.py
│
├── Mediciones/
│   ├── 1.csv
│   ├── 2.csv
│   └── ...
│
├── Procesados/
│   ├── cal1.txt
│   ├── cal2.txt
│   ├── calfiles.txt
│   └── ...
│
├── README.md
├── LICENSE
└── .gitignore
```

Experimental data should not be uploaded to a public repository unless sharing them is permitted.

## Requirements

- Python 3.14.6
- NumPy

Install NumPy with:

```bash
pip install numpy
```

No additional Python libraries are required.

## Usage

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/eem-processing-pipeline.git
```

### 2. Enter the project folder

```bash
cd eem-processing-pipeline
```

### 3. Add the CSV files

Place the instrument-generated files inside:

```text
Mediciones/
```

### 4. Run the program

```bash
python process_eem.py
```

The `Procesados` folder is created automatically when it does not exist.

## Data Validation

Before generating an output matrix, the program verifies that the numerical data do not contain missing or non-numeric values.

When an invalid value is found, the program reports:

- The affected filename.
- The CSV row.
- The CSV column.
- A description of the error.

An error in one file does not prevent the remaining files from being processed.

## Validation Against MATLAB

The matrices generated with Python were compared with matrices generated using the original MATLAB preprocessing routine.

For the evaluated files, the comparison confirmed:

- Identical matrix dimensions.
- Identical intensity-column selection.
- Identical numerical values.
- Maximum absolute numerical difference of `0.0`.

The output files use fixed-width scientific notation to reproduce the format generated by MATLAB ASCII exports:

```python
np.savetxt(
    archivo_salida,
    datos,
    fmt="%16.7e",
    delimiter=""
)
```

## Current Limitations

The pipeline depends on the specific CSV structure used during development.

Changes in instrument configuration or export format may require adjustments to:

- The number of skipped header rows.
- The delimiter.
- The arrangement of wavelength and intensity columns.
- The filename convention.

The program currently processes EEM files but does not perform visualization, spectral correction or chemometric modeling.

## Planned Development

The long-term objective is to automate a larger portion of the fluorescence data-analysis workflow.

Possible future additions include:

- Automatic extraction of excitation and emission axes.
- EEM contour plots.
- Three-dimensional EEM visualization.
- Rayleigh scattering treatment.
- Raman scattering treatment.
- Automatic construction of calibration datasets.
- U-PLS/RBL model training.
- Model validation and diagnostic reports.
- Prediction of xanthohumol concentrations in commercial beer samples.

These features are planned and are not included in the current version.

## Development and Attribution

The preprocessing requirements were based on an existing MATLAB routine provided by the thesis supervisor and used in the laboratory to process individual instrument files.

The batch-processing workflow, validation strategy, file organization and automation design were developed by **Daniel Saud Allendes**.

The Python implementation was developed and refined with AI assistance. Its output was tested against the original MATLAB routine to verify numerical equivalence.

## Skills Demonstrated

This project demonstrates the use of Python to automate a real analytical laboratory workflow, including:

- Scientific data preprocessing.
- Batch file processing.
- NumPy array manipulation.
- Input validation.
- Error handling.
- Natural filename sorting.
- Reproducibility testing.
- Cross-language validation between Python and MATLAB.
- Translation of laboratory requirements into an automated workflow.

## Author

**Daniel Saud Allendes**  
Biochemistry undergraduate student  
Pontificia Universidad Católica de Valparaíso  
Chile

## License

This project is distributed under the MIT License.

