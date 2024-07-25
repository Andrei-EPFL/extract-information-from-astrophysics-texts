python -m spacy download en_core_web_lg -q
python -m spacy download en_core_web_trf -q
python -m spacy init fill-config ./base_config.cfg ./config.cfg

python -m spacy train config.cfg --output ./output/ --paths.train ../spacy_train_dataset.spacy --paths.dev ../spacy_val_dataset.spacy
