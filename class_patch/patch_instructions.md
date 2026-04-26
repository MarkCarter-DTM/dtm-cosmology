# Patch Instructions

To implement the Open Dimensional Transit Model (DTM), we bypass the need to distribute a full, bloated fork of the CLASS repository. Instead, we use a clean `.patch` file that modifies only the relevant background integration and parameter parsing files.

## Step-by-Step Implementation

1. **Clone the official CLASS repository**:
   Navigate to the root directory where you want CLASS to live and clone it:
   ```bash
   git clone https://github.com/lesgourg/class_public.git
   cd class_public
   ```

2. **Copy the Patch File**:
   Copy the `dtm_background.patch` file from this package into the root of the `class_public` directory.

3. **Apply the Patch**:
   Apply the patch using Git:
   ```bash
   git apply dtm_background.patch
   ```
   *(Note: This modifies `include/background.h`, `source/background.c`, and `source/input.c` to add the DTM parameters and ODEs).*

4. **Compile the Modified Engine**:
   Run the standard CLASS build commands:
   ```bash
   make class
   ```

5. **Install the Python Wrapper**:
   Install the `classy` python wrapper so the analysis scripts can access it:
   ```bash
   pip install .
   ```

You are now ready to run DTM models!
