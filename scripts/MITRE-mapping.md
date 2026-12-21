### T1110 — Brute Force

Brute Force is a relevant technique within Identity and Access Management (IAM), as adversaries may use it to gain unauthorized access to services or privileged accounts. Adversaries may attempt to guess passwords directly against a service, conduct password spraying using commonly used passwords across multiple accounts, reuse compromised credentials obtained from data breaches, or attempt to crack password hashes offline.

In this lab, 15 consecutive failed authentication attempts targeting an administrative account, followed by a successful authentication from the same source IP address, demonstrated activity consistent with **T1110.001 — Password Guessing**. The subsequent privileged activity provided further justification for escalating the alert and investigating a potential account compromise.

Effective defenses against brute-force attacks include multi-factor authentication, strong password policies aligned with NIST guidelines, authentication rate limiting, and continuous monitoring 
with automated alerts triggered by suspicious authentication patterns.


### T1078 - Valid Accounts

Valid Accounts allow for access to higher priviledges, which can propose various risks. This method can even be applied by insider threats attempting privledge escalation, or having accounts with excess priviledge. Compromised valid accounts could allow adversaries unrestricted access to a network, and this activity may go undetected, especially if the attacker does not employ malware or other tools. Another method of this would be an adversary or insider threat using a former authorized user's inactive account, which was not deactivated upon the time that user left the organization as necessary. 

Mitigations for these attacks would be account use policies, which only allow specific IPs or devices to gain access to an account. Multi-factor authentication would also help to verify the user accessing an account is truly the individual tied to that credential. Location and IP-based access/authentication can also ensure that a user belongs to an organization as they are onsite, and are not attempting to access from an unrecognized location, triggering an alert notifying the organization that a suspicious login was detected. Finally user-access management and least priviledge can be vital, in ensuring only accounts that need certain access receive it, and nothing more than what is needed to complete duties. Removing accounts when a member leaves an organization can also prevent backdoors and reduce risk of adveraries gaining unintended access.
