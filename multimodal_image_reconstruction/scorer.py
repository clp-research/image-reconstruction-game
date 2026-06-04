from clemcore.clemgame.legacy.scorer import GameScorer
from typing import List, Dict, Text
import clemcore.clemgame.metrics as metrics


class MultimodalImageReconstructionGameScorer(GameScorer):
    def __init__(self, game_name: str, experiment_config, game_instance):
        super().__init__(game_name, experiment_config, game_instance)


    def compute_scores(self, episode_interactions: dict) -> None:
        
        turn_scores = []

        
        for turn_idx, turn in enumerate(episode_interactions.get("turns", [])):
            # log request count
            request_count = 1
            self.log_turn_score(turn_idx, "request_count", request_count)
            turn_scores.append(request_count)
        
        # log episode score
        episode_score = episode_interactions.get("Score", 0)
        self.log_episode_score(metrics.BENCH_SCORE, episode_score)
        
        # Log standard metrics required by clem eval
        self.log_episode_score(metrics.METRIC_ABORTED, 0)
        self.log_episode_score(metrics.METRIC_LOSE, 0)
        self.log_episode_score(metrics.METRIC_SUCCESS, 1)
        self.log_episode_score(metrics.METRIC_REQUEST_COUNT, 1) # check this
        self.log_episode_score(metrics.METRIC_REQUEST_COUNT_PARSED, 1)
        self.log_episode_score(metrics.METRIC_REQUEST_COUNT_VIOLATED, 0)
        self.log_episode_score(metrics.METRIC_REQUEST_SUCCESS_RATIO, 1.0)
        
        return None
