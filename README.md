# Eurostar UAT Journey Search Prototype

This is a minimal Python prototype designed to demonstrate a two-step process for querying the Eurostar UAT REST API: 
(1) obtaining a Bearer Access Token via Basic Authentication, and 
(2) using that token to execute a train journey search based on specified criteria.

The results are parsed and displayed in a clear, formatted Markdown table, summarizing available fare options and any applied discounts.

🚀 Getting StartedPrerequisitesThis project requires Python 3.x and the requests library for handling HTTP connections.Install Python: Ensure you have Python installed on your system.Install Dependencies: It is highly recommended to use a virtual environment (venv).Bash# Create a virtual environment
python -m venv venv

# Activate the virtual environment

# On macOS/Linux:
source venv/bin/activate
# On Windows:
.\venv\Scripts\activate

# Install the required libraries
pip install requests
Project FilesFileDescriptioneurostar_search_final.pyThe main prototype script.requirements.txtLists the requests dependency..gitignoreEnsures environment files (venv/, __pycache__) are ignored.
⚙️ Configuration & CredentialsThe authentication and API details are hardcoded within the script for simplicity (as requested for a prototype).API DetailValue/SourceEndpointToken URLhttps://api.eurostar-uat-acc.cloud.sqills.com/oauth/v2/tokenAuthenticationSearch URLhttps://api.eurostar-uat-acc.cloud.sqills.com/api/v2/orientation/journey-searchSearchBasic Auth HeaderHardcoded Client ID/SecretStep 1 (Token)Username/Passworde4b.uk.uat / E4b.uk.uat@123Step 1 (Token)Note: In a production environment, the client secret and credentials would be stored securely using environment variables or a secrets manager, not hardcoded in the script.💻 How to Run the PrototypeMake sure your virtual environment is activated.Run the main script from your terminal:Bashpython eurostar_search_final.py
Running the SearchThe script will walk you through three main steps:Getting Access Token: The script automatically attempts to connect and retrieve the Bearer Token using the hardcoded credentials and Basic Auth header.Input Parameters (Step 2): You will be prompted to enter journey details. You can hit Enter for each prompt to use the default values (e.g., London to Paris, sample contract code).Journey Search (Step 3): The token is used in the Authorization: Bearer header, and the search is executed.Example OutputIf the search is successful, the output will display a formatted table for the available fare options for each found journey:✅ Journey Search Successful.
