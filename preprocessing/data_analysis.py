
from utils.dataset_loader import SatelliteDatasetLoader

# Load the P-1 dataset
loader = SatelliteDatasetLoader()
data = loader.load_channel("P-1")

train_df = data["train_data"]
test_df = data["test_data"]

print("\n===== DATASET OVERVIEW =====")

print("\nTraining shape:", train_df.shape)
print("Testing shape:", test_df.shape)

print("\nColumns:")
print(train_df.columns.tolist())

print("\n===== DATA TYPES =====")
print(train_df.dtypes)

print("\n===== MISSING VALUES =====")
print("Training:")
print(train_df.isnull().sum())

print("\nTesting:")
print(test_df.isnull().sum())

print("\n===== DUPLICATE RECORDS =====")
print("Training:", train_df.duplicated().sum())
print("Testing:", test_df.duplicated().sum())

print("\n===== TELEMETRY VALUE STATISTICS =====")
print(train_df["value"].describe())

print("\n===== COMMAND FEATURE ANALYSIS =====")

command_columns = [
    col for col in train_df.columns
    if col.startswith("cmd_")
]

for col in command_columns:
    print(
        col,
        "Unique values:", train_df[col].nunique(),
        "Standard deviation:", train_df[col].std()
    )
