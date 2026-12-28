import ast
from pathlib import Path

import numpy as np
import pandas as pd
from huggingface_hub import hf_hub_download


class SatelliteDatasetLoader:

    REPO_ID = "appleparan/telemanom"

    def __init__(self, dataset_path="data/raw/telemanom/data"):
        self.dataset_path = Path(dataset_path)

    def resolve_file(self, local_path, remote_filename):

        # Use local dataset if it already exists
        if local_path.exists():
            return local_path

        # Otherwise download the required file from Hugging Face
        print(f"Downloading dataset file: {remote_filename}")

        downloaded_path = hf_hub_download(
            repo_id=self.REPO_ID,
            filename=remote_filename,
            repo_type="dataset"
        )

        return Path(downloaded_path)

    def parse_list(self, value):

        if isinstance(value, (list, tuple, np.ndarray)):
            return list(value)

        if isinstance(value, str):

            try:
                return ast.literal_eval(value)

            except (ValueError, SyntaxError):

                cleaned = value.strip().strip("[]")

                if not cleaned:
                    return []

                return [
                    item.strip().strip("'\"")
                    for item in cleaned.split(",")
                ]

        raise ValueError("Unsupported annotation format.")

    def load_channel(self, channel_id="P-1"):

        train_path = self.resolve_file(
            self.dataset_path / "train" / f"{channel_id}.parquet",
            f"data/train/{channel_id}.parquet"
        )

        test_path = self.resolve_file(
            self.dataset_path / "test" / f"{channel_id}.parquet",
            f"data/test/{channel_id}.parquet"
        )

        labels_path = self.resolve_file(
            self.dataset_path / "labeled_anomalies.parquet",
            "data/labeled_anomalies.parquet"
        )

        train_df = pd.read_parquet(train_path)
        test_df = pd.read_parquet(test_path)
        labels_df = pd.read_parquet(labels_path)

        train_values = train_df["value"].to_numpy(dtype=float)
        test_values = test_df["value"].to_numpy(dtype=float)

        label_row = labels_df[
            labels_df["chan_id"] == channel_id
        ]

        if label_row.empty:
            raise ValueError(
                f"No annotations found for {channel_id}"
            )

        label = label_row.iloc[0]

        intervals = self.parse_list(
            label["anomaly_sequences"]
        )

        classes = self.parse_list(
            label["class"]
        )

        intervals = [
            tuple(map(int, interval))
            for interval in intervals
        ]

        classes = [
            str(item).strip()
            for item in classes
        ]

        if len(intervals) != len(classes):
            raise ValueError(
                "Anomaly intervals and classes do not match."
            )

        for start, end in intervals:

            if (
                start < 0
                or end < start
                or end >= len(test_values)
            ):
                raise ValueError(
                    f"Invalid annotation interval: {(start, end)}"
                )

        return {
            "channel_id": channel_id,
            "spacecraft": label["spacecraft"],
            "train_data": train_df,
            "test_data": test_df,
            "train_values": train_values,
            "test_values": test_values,
            "anomaly_intervals": intervals,
            "anomaly_classes": classes
        }