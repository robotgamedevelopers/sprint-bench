"""Classify observations for one exact card revision under a fixed, documented protocol."""
FLASH_MODELS = ('inky', 'deepseek-v4.1', 'haiku', 'luna', 'hydrogen')
PRO_PEERS = ('sonnet', 'terra', 'hydrogen')
MODELS = set(FLASH_MODELS) | set(PRO_PEERS) | {'inky-pro', 'minimax-m4'}
STATUSES = {'pass', 'model_miss', 'timeout', 'infra', 'unknown'}


def classify(observations, *, card_pin, protocol, promptness_review=None):
    """Return a verified tier or None. Assess promptness against the documented protocol."""
    if set(observations) - set(MODELS):
        raise ValueError('unrecognized model')
    for row in observations.values():
        if row['status'] not in STATUSES:
            raise ValueError('unrecognized outcome')
    if not card_pin or not protocol:
        raise ValueError('a card pin and fixed protocol are required')
    observations = {model: row for model, row in observations.items()
                    if row.get('card_pin') == card_pin and row.get('protocol') == protocol}

    def outcome(model):
        row = observations.get(model, {})
        return row.get('status', 'unknown') if row.get('attempts') == 1 else 'unknown'

    if outcome('inky') == 'model_miss':
        if all(outcome(model) == 'pass' for model in PRO_PEERS):
            return 'pro'
        return None
    if promptness_review != 'prompt-first-solves':
        return None
    for model in FLASH_MODELS:
        row = observations.get(model, {})
        if (row.get('status') != 'pass' or row.get('attempts') != 1
                or not isinstance(row.get('elapsed_seconds'), (int, float))
                or not 0 < row['elapsed_seconds'] < float('inf')):
            return None
    return 'flash'
