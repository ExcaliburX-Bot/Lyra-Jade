"""上线部署系列的原文存档（摘录）：写到 data 分支的 sources/<sha12>.txt。摘录是从官方页面原样复制的段落。
用法：python3 tools/tutorial/ship_sources.py /tmp/dataw"""
import os, sys, subprocess
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
FETCHED = "2026-12-16T11:10:00.000Z"
A = {
"https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Tools_and_setup/set_up_a_local_testing_server": ("MDN：How do you set up a local testing server?（2026-11-02 更新），摘录", """
If the web address path starts with file:// followed by the path to the file on your local hard drive (or localhost: or http://127.0.0.1 ; see Running a local HTTP server), the loaded file is on your local hard drive. In contrast, if you view one of our examples hosted on GitHub (or another remote server), the web address will start with https:// ; this indicates that the file is remote and has been received via HTTPS.
Some examples won't run if you open them directly in the browser using a file:// URL. This can be due to a variety of reasons, the most likely being:
They feature asynchronous requests. Some browsers (including Chrome) will not run async requests (see Making network requests with JavaScript) if you just run the example from a local file. This is because of security restrictions.
They feature a server-side language. Server-side languages (such as PHP or Python) require a special server to interpret the code and deliver the results.
They include other files. Browsers commonly treat requests to load resources using the file:// scheme as cross-origin requests. So if you load a local file that includes other local files, this may trigger a CORS error.
To avoid the problems associated with running local files, we need to test such examples by running them through a local web server.
Live Preview uses a local server at http://127.0.0.1:3000 to serve the files.
npx http-server -o -p 9999 -c-1
This hosts all files in the current directory on localhost:9999, loading index.html automatically.
# On macOS and Linux, run python3 -m http.server  # On Windows, run py -3 -m http.server
By default, this hosts all files in the current directory on localhost:8000, loading index.html automatically. If index.html doesn't exist, then the directory contents are displayed instead, allowing you to choose a file to load.
Note: If you already have a server running on port 8000, you can choose another port by running the server command followed by an alternative port number, for example, python3 -m http.server 7800 . You can then access your content at localhost:7800 .
If you're working with a web framework, usually the framework will provide its own development server.
"""),
"https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits": ("GitHub Docs：GitHub Pages limits，摘录", """
GitHub Pages is not intended for or allowed to be used as a free web-hosting service to run your online business, e-commerce site, or any other website that is primarily directed at either facilitating commercial transactions or providing commercial software as a service (SaaS). GitHub Pages sites shouldn't be used for sensitive transactions like sending passwords or credit card numbers.
GitHub Pages source repositories have a recommended limit of 1 GB.
Published GitHub Pages sites may be no larger than 1 GB.
GitHub Pages sites have a soft bandwidth limit of 100 GB per month.
GitHub Pages sites have a soft limit of 10 builds per hour. This limit does not apply if you build and publish your site with a custom GitHub Actions workflow.
"""),
"https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site": ("GitHub Docs：Creating a GitHub Pages site，摘录", """
GitHub Pages is available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server.
If the account that owns the repository uses GitHub Free or GitHub Free for organizations, the repository must be public.
GitHub Pages sites are publicly available on the internet, even if the repository for the site is private (if your plan or organization allows it). If you have sensitive data in your site's repository, you may want to remove the data before publishing.
Create the entry file for your site. GitHub Pages will look for an index.html, index.md, or README.md file as the entry file for your site.
Under your repository name, click Settings.
In the "Code, planning, and automation" section of the sidebar, click Pages.
To see your published site, under "GitHub Pages," click Visit site.
It can take up to 10 minutes for changes to your site to publish after you push the changes to GitHub.
"""),
"https://docs.github.com/en/pages/getting-started-with-github-pages/troubleshooting-404-errors-for-github-pages-sites": ("GitHub Docs：Troubleshooting 404 errors for GitHub Pages sites，摘录", """
GitHub Pages will look for an index.html file as the entry file for your site.
The entry file must be at the top level of your chosen publishing source. For example, if your publishing source is the /docs directory on the main branch, your entry file must be located in the /docs directory on a branch called main.
The name of the index.html file is case sensitive. For example, Index.html will not work.
The name of the file should be index.html, not index.HTML or any other variation.
If your GitHub Pages site is private and you see a 404 error, you may need to clear your browser's cache.
"""),
"https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site": ("GitHub Docs：Managing a custom domain for your GitHub Pages site，摘录", """
Make sure you add your custom domain to your GitHub Pages site before configuring your custom domain with your DNS provider. Configuring your custom domain with your DNS provider without adding your custom domain to GitHub could result in someone else being able to host a site on one of your subdomains.
DNS changes can take up to 24 hours to propagate.
To set up an apex domain, such as example.com, you must configure a custom domain in your repository settings and at least one ALIAS, ANAME, or A record with your DNS provider.
To create A records, point your apex domain to the IP addresses for GitHub Pages.
> EXAMPLE.COM    3600    IN A     185.199.108.153
> EXAMPLE.COM    3600    IN A     185.199.109.153
> EXAMPLE.COM    3600    IN A     185.199.110.153
> EXAMPLE.COM    3600    IN A     185.199.111.153
If your DNS provider automatically sets a default record, remove it before continuing.
Optionally, to enforce HTTPS encryption for your site, select Enforce HTTPS. It can take up to 24 hours before this option is available.
If you are using an apex domain as your custom domain, we recommend also setting up a www subdomain. If you configure the correct records for each domain type through your DNS provider, GitHub Pages will automatically create redirects between the domains.
Navigate to your DNS provider and create a CNAME record for the www subdomain that points to your GitHub Pages default domain. For example, if your site is located at <user>.github.io, you should create a CNAME record that points www.example.com to <user>.github.io
"""),
"https://docs.github.com/en/pages/getting-started-with-github-pages/securing-your-github-pages-site-with-https": ("GitHub Docs：Securing your GitHub Pages site with HTTPS，摘录", """
HTTPS adds a layer of encryption that prevents others from snooping on or tampering with traffic to your site. You can enforce HTTPS for your GitHub Pages site to transparently redirect all HTTP requests to HTTPS.
All GitHub Pages sites, including sites that are correctly configured with a custom domain, support HTTPS and HTTPS enforcement.
GitHub Pages sites created after June 15, 2016, and using github.io domains are served over HTTPS automatically.
RFC3280 states that the maximum length of the common name should be 64 characters. Therefore, the entire domain name of your GitHub Pages site must be less than 64 characters long for a certificate to be successfully created.
Under "GitHub Pages," select Enforce HTTPS.
When you set or change your custom domain in the Pages settings, an automatic DNS check begins. This check determines if your DNS settings are configured to allow GitHub to obtain a certificate automatically. If the check is successful, GitHub queues a job to request a TLS certificate from Let's Encrypt.
If you enable HTTPS for your GitHub Pages site but your site's HTML still references images, CSS, or JavaScript over HTTP, then your site is serving mixed content. Serving mixed content may make your site less secure and cause trouble loading assets.
To remove your site's mixed content, make sure all your assets are served over HTTPS by changing http:// to https:// in your site's HTML.
"""),
"https://developers.cloudflare.com/pages/get-started/direct-upload/": ("Cloudflare Docs：Pages Direct Upload，摘录", """
For new static sites and CLI deployments, use Workers Static Assets to deploy with wrangler deploy or Direct Upload for Workers.
Direct Upload enables you to upload your prebuilt assets to Pages and deploy them to the Cloudflare global network. You should choose Direct Upload over Git integration if you want to integrate your own build platform or upload from your local computer.
If you choose Direct Upload, you cannot switch to Git integration later. You will have to create a new project with Git integration to use automatic deployments.
Drag and drop: A zip file or single folder of assets.
"""),
"https://developers.cloudflare.com/pages/platform/limits/": ("Cloudflare Docs：Pages Limits，摘录", """
Builds per month 500 5,000 20,000
Cloudflare Pages sites can contain up to 20,000 files on the Free plan.
The maximum file size for a single Cloudflare Pages site asset is 25 MiB.
"""),
"https://developers.cloudflare.com/pages/configuration/rollbacks/": ("Cloudflare Docs：Pages Rollbacks，摘录", """
Rollbacks allow you to instantly revert your project to a previous production deployment.
Any production deployment that has been successfully built, and has not been deleted, is a valid rollback target. Deployments older than 30 days are deleted, except your 100 most recent and your current production deployment, and you cannot roll back to a deleted deployment.
Select your Pages project and go to Deployments.
Browse the All deployments list, select the three-dot actions menu for the desired target, and select Rollback to this deployment.
"""),
"https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Web_mechanics/What_is_a_domain_name": ("MDN：What is a Domain Name?，摘录", """
Domain names are a key part of the Internet infrastructure. They provide a human-readable address for any web server available on the Internet.
Any Internet-connected computer can be reached through a public IP Address, either an IPv4 address (e.g., 192.0.2.172) or an IPv6 address.
Computers can handle such addresses easily, but people have a hard time finding out who is running the server or what service the website offers. IP addresses are hard to remember and might change over time.
To solve all those problems we use human-readable addresses called domain names.
"""),
"https://developer.mozilla.org/en-US/docs/Glossary/DNS": ("MDN Glossary：DNS，摘录", """
DNS (Domain Name System) is a hierarchical and decentralized naming system for Internet-connected resources. DNS maintains a list of domain names along with the resources, such as IP addresses, that are associated with them.
The most prominent function of DNS is the translation of human-friendly domain names (such as mozilla.org) to a numeric IP address (such as 192.0.2.172); this process of mapping a domain name to the appropriate IP address is known as a DNS lookup.
"""),
"https://docs.github.com/en/get-started/using-git/about-git": ("GitHub Docs：About Git，摘录", """
A version control system, or VCS, tracks the history of changes as people and teams collaborate on projects together. As developers make changes to the project, any earlier version of the project can be recovered at any time.
A repository, or Git project, encompasses the entire collection of files and folders associated with a project, along with each file's revision history. The file history appears as snapshots in time called commits. The commits can be organized into multiple lines of development called branches.
Using the GitHub flow, developers simply create a branch to work on updates, commit changes to save them, open a pull request to propose and discuss changes, and merge pull requests once everyone is on the same page.
git init initializes a brand new Git repository and begins tracking an existing directory.
"""),
"https://docs.github.com/en/desktop/managing-commits/reverting-a-commit-in-github-desktop": ("GitHub Docs：Reverting a commit in GitHub Desktop，摘录", """
You can use GitHub Desktop to revert a specific commit to remove its changes from your branch.
When you revert to a previous commit, the revert is also a commit. The original commit also remains in the repository's history.
When you revert multiple commits, it's best to revert in order from newest to oldest. If you revert commits in a different order, you may see merge conflicts.
In the left sidebar, click History.
Right-click the commit you want to revert and click Revert Changes in Commit.
"""),
"https://docs.github.com/en/get-started/git-basics/ignoring-files": ("GitHub Docs：Ignoring files，摘录", """
You can create a .gitignore file in your repository's root directory to tell Git which files and directories to ignore when you make a commit.
GitHub maintains an official list of recommended .gitignore files for many popular operating systems, environments, and languages in the "github/gitignore" public repository.
If you want to ignore a file that is already checked in, you must untrack the file before you add a rule to ignore it.
"""),
"https://vite.dev/guide/env-and-mode": ("Vite：Env Variables and Modes，摘录", """
Variables prefixed with VITE_ will be exposed in client-side source code after Vite bundling. To prevent accidentally leaking env variables to the client, avoid using this prefix.
VITE_* variables should not contain sensitive information such as API keys. The values of these variables are bundled into your source code at build time. For production deployments, consider a backend server or serverless/edge functions to properly secure secrets.
.env.local          # loaded in all cases, ignored by git
.env.*.local files are local-only and can contain sensitive variables. You should add *.local to your .gitignore to avoid them being checked into git.
"""),
"https://nextjs.org/docs/pages/guides/environment-variables": ("Next.js Docs：How to use environment variables in Next.js，摘录", """
Non-NEXT_PUBLIC_ environment variables are only available in the Node.js environment, meaning they aren't accessible to the browser (the client runs in a different environment).
In order to make the value of an environment variable accessible in the browser, Next.js can "inline" a value, at build time, into the js bundle that is delivered to the client, replacing all references to process.env.[variable] with a hard-coded value. To tell it to do this, you just have to prefix the variable with NEXT_PUBLIC_.
The default create-next-app template ensures all .env files are added to your .gitignore. You almost never want to commit these files to your repository.
"""),
"https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection": ("GitHub Docs：Push protection，摘录", """
Push protection is a secret scanning feature designed to prevent hardcoded credentials, such as secrets or tokens, from ever being pushed to your repository. Rather than alerting you to credential leaks after the fact, push protection blocks pushes that contain secrets before they reach your repository.
When push protection detects a potential secret during a push attempt, it will block the push and provide a detailed message explaining the reason for the block. You will need to review the code in question, remove any sensitive information, and reattempt the push.
"""),
"https://docs.github.com/en/code-security/secret-scanning/working-with-secret-scanning-and-push-protection/push-protection-for-users": ("GitHub Docs：Managing push protection for users，摘录", """
Push protection for users is on by default for public repositories
"""),
"https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository": ("GitHub Docs：Removing sensitive data from a repository，摘录", """
If the sensitive data is a secret, such as a password, token, or credential, first revoke or rotate the secret. Once the secret has been revoked or rotated and can no longer be used for access, you generally don't need to rewrite repository history.
High risk of recontamination: It is unfortunately easy to re-push the sensitive data to the repository and make a bigger mess.
"""),
"https://developer.chrome.com/docs/devtools/open": ("Chrome for Developers：Open Chrome DevTools，摘录", """
To inspect, right-click an element on a page and select Inspect.
Windows or Linux Ctrl + Shift + C Ctrl + Shift + J F12
Mac Cmd + Option + C Cmd + Option + J Fn + F12
"""),
"https://developer.chrome.com/docs/devtools/console": ("Chrome for Developers：Console overview，摘录", """
Use the Console to test and debug Javascript web applications.
The Console has 2 main uses: viewing logged messages and running JavaScript.
"""),
}
if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/dataw"
    for url, (note, text) in A.items():
        sha = subprocess.check_output(["node", os.path.join(ROOT, "tools/check/sha.mjs"), url], text=True).strip()
        open(os.path.join(out, "sources", sha + ".txt"), "w").write(f"URL: {url}\nFETCHED: {FETCHED}\nNOTE: {note}\n\n{text.strip()}\n")
    print(len(A), "archives")
