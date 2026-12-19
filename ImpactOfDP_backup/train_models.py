from recbole.quick_start import run_recbole
import argparse
import os
import torch
import gc

if __name__ == '__main__':

    base_config = {
        "dataset": "ml1m",
        "model": "MultiVAE",
        "learner": "adam",
        "use_gpu": True,
        "gpu_id": 0,

        # Authors' published MultiVAE settings
        "learning_rate": 0.01,
        "dropout_prob": 0.5,
        "latent_dimension": 64,
        "mlp_hidden_size": [800],

        "data_path": "/content/ImpactOfDP/dataset/",
        "benchmark_filename": ["train", "val", "test"],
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
    parser.add_argument("--eps", required=True, type=str)
    parser.add_argument("--seeds", default="0,1,2,3,4", type=str)

    args = parser.parse_args()

    # Split comma-separated values, with or without spaces
    epsilons = [x.strip() for x in args.eps.split(",")]
    seeds = [int(x.strip()) for x in args.seeds.split(",")]

    for eps in epsilons:
        new_config = base_config.copy()

        if eps == "nodp":
            new_config["benchmark_filename"] = ["train", "val", "test"]
            checkpoint_dir = "/content/drive/MyDrive/ImpactOfDP_backup/saved/ml1m/MultiVAE/nodp/"
        else:
            new_config["benchmark_filename"] = [
                "train_e" + eps, "val", "test"
            ]
            checkpoint_dir = (
                "/content/drive/MyDrive/ImpactOfDP_backup/saved/ml1m/MultiVAE/e"
                + eps + "/"
            )

        os.makedirs(checkpoint_dir, exist_ok=True)
        new_config["checkpoint_dir"] = checkpoint_dir

        for seed in seeds:
            print(f"\nTraining MultiVAE: epsilon={eps}, seed={seed}")
            new_config["seed"] = seed

            run_recbole(config_dict=new_config, saved=True)

            torch.cuda.empty_cache()
            gc.collect()
