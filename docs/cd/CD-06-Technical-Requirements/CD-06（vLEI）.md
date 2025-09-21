Source: `docs/samples/vlei/2025-04-16_vlei-egf-v30-technical-requirements-part-1-keri-infrastructure-2024_v13_final_reflow.md`

# PDF Content: 2025-04-16_vlei-egf-v3.0-technical-requirements-part-1-keri-infrastructure-2024_v1.3_final.pdf

#project/GF #resource #pdf-content

---

## 📄 **Document Information**

**Original File**: `2025-04-16_vlei-egf-v3.0-technical-requirements-part-1-keri-infrastructure-2024_v1.3_final.pdf`  
**Conversion Date**: 2025-09-16  
**Converter Version**: 1.3  

---

## 📝 **Content（抜粋・主要規範）**

### 1  KERI Specifications
- [MUST] Previous versions explicitly cited by policies MUST be supported for 18 months.  
- [MUST] New versions MUST be implemented within 12 months after final approval.  
- [MUST NOT] Implementers MUST NOT use breaking changes until the adoption period ends; newer versions must run in backward-compatible mode until then.

### 2  Backer Management
- [MUST] Witness Pool MUST use KAWA with a sufficient majority threshold on a minimum pool of 5 Witnesses.  
- [SHOULD] Use access control independent of Controller keys for Witness hosts.  
- [MUST] Publish Witness OOBIs via at least one discovery mechanism (Well-Known URI, searchable OOBIs, KERI DHT, DID resolvers, ledgers).  
- [SHOULD] Registrar: use only one Registrar at a time for a given KEL.  
- [MUST] Registrar MUST use a GLEIF-approved DID Method down to the ledger-specific level.  
- [MUST] Hybrid MUST use only one type per KEL; MAY mix types per Delegated KELs in a delegation hierarchy.

### 3  Watcher Management
- [SHOULD] Validators SHOULD choose Watchers carefully; integrity depends on it.  
- [MAY] Validators MAY choose any number of Watchers.  
- [SHOULD] If self-managed Watcher pool: minimum 3 Watchers with threshold 2; if more than 3, use KAWA sufficient majority thresholds.  
- [SHOULD] If using a service, choose one that at minimum self-asserts compliance with the vLEI EGF.

### 4  Key Management
- [MUST] All key-pairs MUST use ~128-bit cryptographic strength (including entropy for seeds/salts).  
- [MUST] ACDC Issuer and Issuee AIDs MUST be transferable.  
- [MUST] Pre-rotated next keys MUST be protected with the highest level of protection, commensurate with asset value.  
- [MUST] Non-delegated pre-rotated keys (root level) MUST have the very highest protection; loss is unrecoverable.  
- [MAY] Delegated pre-rotated keys MAY use lower protection (delegations require both Delegator and Delegatee signatures).  
- [SHOULD] Signature creation infrastructure in a TEE; impose MFA access control on Witnesses.  
- [MUST] Signature verification MUST observe best practices for code delivery/library usage;  
- [SHOULD] Protect verification with TEE and/or Watcher pool; protection commensurate with verifier risk.

### 5  GLEIF KERI Profile
- 5.1 Root AID Inception  
  - [MUST] GLEIF MUST hold a Root AID genesis event with ≥3 Witnesses.  
  - [MUST] Publish OOBI at multiple EV-HTTPS-protected servers; store on GitHub; share on social media.  
- 5.2 Root AID  
  - [MUST] Root AID MUST be threshold multisig; Key-Pair Creation and Storage MUST be in a TEE; each key-pair in multisig MUST use a non-co-located TEE.  
  - [SHOULD] Signature Creation SHOULD be in a TEE; Signature Verification SHOULD be in a TEE.  
- 5.3 Root Witness Pool  
  - [MUST] ≥5 Witnesses with KAWA thresholds; distribution constraints:  
    - Any single host provider < threshold; any single continent < threshold; any single jurisdiction < threshold.  
  - [MAY/MUST/SHOULD] Key store may reside on host; MUST use dedicated permissions; secrets MUST be encrypted and loaded dynamically; key store MUST be on different device; HSM SHOULD be used; TEE MAY be used.  
- 5.4 Internal Delegated AIDs (GIDAs)  
  - Same as Root AID except Key-Pair Creation/Storage SHOULD be in TEE; each key-pair in multisig SHOULD use non-co-located TEE.  
- 5.5 External Delegated AIDs (GEDAs)  
  - Same as GIDAs.  
- 5.6 GLEIF Witness Network  
  - [MUST] GLEIF MUST set up and maintain its own Witness pool.  
- 5.7 GLEIF Watcher Network  
  - [SHOULD] Watcher pool ≥3 with threshold 2; larger pools MUST use KAWA thresholds.  
  - [MUST/SHOULD] Key stores permissions; dynamic encryption; separation of devices; HSM/TEE optional as specified.  
- 5.8 GLEIF Key Management  
  - [MUST] Holders of cryptographic keys MUST be confidential (per internal policy).  
  - [SHOULD] Signing keys prophylactically rotated no more often than 6 months and no less often than 2 years on unpredictable schedule.  
  - [MUST] Rotate on likelihood of compromise; keep time/place confidential until after rotation.  
  - [SHOULD/MUST] Encryption keys rotated quarterly (SHOULD) and MUST on host config change.  
  - [MUST] Use OOB MFA to approve delegated AID rotations; [SHOULD] use off-the-shelf MFA tool.

### 6  Qualified vLEI Issuer (QVI) KERI Profile
- 6.1 Distribution  
  - [SHOULD] Encourage diverse QVI distribution across jurisdictions/geographies.  
- 6.2 Delegated AIDs  
  - [MUST] QVIs MUST use Delegated AIDs from GLEIF for issuing all vLEIs.  
  - [MUST] Use ≥3-signers multisig with threshold 2; each key-pair in multisig MUST use a non-co-located key store.  
  - [SHOULD] Key-Pair Creation/Storage in TEE; Signature Creation/Verification in TEE; [MAY] Protect delegated pre-rotated AID keys with TEE.  
- 6.3 Endorser Support  
  - [MUST] Use either a Witness Pool or a Ledger Registrar for endorsement.  
  - Witness Pool: same key store, encryption, HSM/TEE recommendations as 5.3.  
  - Ledger Registrar: same key store, encryption, separation, HSM/TEE recommendations.  
- 6.4 Watchers  
  - [SHOULD] Pool ≥3 with threshold 2; larger pools MUST use KAWA thresholds; same key store/encryption/TEE/HSM patterns.  
- 6.5 Key Management  
  - [MUST] Confidential holders; [SHOULD] prophylactic rotations schedule; [MUST] GLEIF External GARs approve QVI rotation ≥6 months from last; [MUST] rotate on likelihood of compromise; [MUST] keep time/place confidential; [SHOULD/MUST] encrypting key rotations as specified.  
- 6.6 Delegation  
  - [MUST] Qualified vLEI Issuer MUST perform delegations within its operations.  
- 6.7 Key Compromise Monitoring  
  - [MUST] Monitor public Witnesses for erroneous/malicious issuance/revocation to inform recovery.  
  - [SHOULD] Provide capability to challenge issuance, revocation, or data in vLEIs.  
- 6.8 Key Compromise Recovery  
  - [MUST] Report to GLEIF within 24 hours; investigate; fork KEL with recovery Rotation Event; submit to GLEIF; publish recovery explanation.  
  - [MAY] GLEIF may disclose compromise and reissue credentials at QVI expense.  
- 6.9 Issuance and Revocation Policies  
  - [MUST] Monitor public Witnesses for issuance/revocation state to inform key recovery.  
- 6.10 Challenge Message Policies  
  - [MUST] Challenge includes cryptographic nonce generated in real time; response MUST be fully signed; Challenger MUST verify nonce equality and that signatures correspond to responder’s AID keys.  
- 6.11 Recommended Versions of vLEI Software  
  - Reference versions (KERIA, SignifyTS, KERIpy) as of 2025-04-16.

---

（注）本サンプルは vLEI Technical Requirements Part 1（KERI）の主要規範項目をそのまま抜粋・要約したものです。完全版は上記 Source を参照してください。
