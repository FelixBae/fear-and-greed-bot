# How to Use:

#### Use the setup script:

1. Make it executable: `chmod +x setup_project.sh`
2. Run it: `./setup_project.sh`

#### Fill out Secrets
1. Duplicate the `.env.example` and rename it to `.env`
2. Fill in your secrets

> Tip: To get an app password in google you need to activate 2FA first!

#### Run the project: `uv run main.py`

#### I recommend making the script executable and then setting up a cronjob.
1. `crontab -e`
2. `0 8 * * * /path/to/executable` -> 0 8 * * * means 08:00 daily