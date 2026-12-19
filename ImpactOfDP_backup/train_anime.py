
from recbole.quick_start import run_recbole
import os
import argparse
import torch
import gc

if __name__ == "__main__":

    base_config = {
        "model": "MultiVAE",
        "learner": "adam",
        "use_gpu": False,

        # Original MultiVAE hyperparameters
        "learning_rate": 0.01,
        "dropout_prob": 0.5,
        "latent_dimension": 64,
        "mlp_hidden_size": [800],

        "train_batch_size": 4096,
        "epochs": 5000,
        "stopping_step": 50,

        "eval_args": {
            "mode": "full",
            "order": "RO",
            "split": None,
            "group_by": "user"
        },

        "train_neg_sample_args": None,
        "metrics": ["Recall"],
        "repeatable": False,
        "shuffle": True,
        "topk": [10],
        "valid_metric": "Recall@10",
        "eval_batch_size": 1000000
    }

    parser = argparse.ArgumentParser()
    parser.add_argument("--tiers", default="1,2,3")
    parser.add_argument("--seeds", default="0")

    args = parser.parse_args()

    tiers = [x.strip() for x in args.tiers.split(",")]
    seeds = [int(x.strip()) for x in args.seeds.split(",")]

    for tier in tiers:

        dataset = f"anime_t{tier}"

        config = base_config.copy()
        config["dataset"] = dataset

        config["data_path"] = (
            "/content/drive/MyDrive/ImpactOfDP_backup/"
            "ImpactOfDP/dataset/anime/"
        )

        config["benchmark_filename"] = [
            "train",
            "val",
            "test"
        ]

        checkpoint_dir = (
            "/content/drive/MyDrive/ImpactOfDP_backup/"
            f"saved/anime/MultiVAE/{dataset}/"
        )

        os.makedirs(checkpoint_dir, exist_ok=True)
        config["checkpoint_dir"] = checkpoint_dir

        for seed in seeds:

            print(f"Training {dataset}, seed={seed}")
            config["seed"] = seed

            run_recbole(config_dict=config, saved=True)

            gc.collect()

    print("Done!")
