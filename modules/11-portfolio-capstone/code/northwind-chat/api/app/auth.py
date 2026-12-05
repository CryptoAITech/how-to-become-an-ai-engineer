"""Sign-in check. The browser signs in with the OIDC provider (Keycloak here) and sends us its access token.
We never see a password: we only check that the token is genuine, unexpired and meant for this API."""
from dataclasses import dataclass

import jwt


@dataclass(frozen=True)
class User:
    sub: str            # the provider's stable user ID
    name: str


class Verifier:
    def __init__(self, issuer, audience, jwks=None, jwks_url=None):
        self.issuer, self.audience = issuer, audience
        url = jwks_url or f"{issuer}/protocol/openid-connect/certs"      # Keycloak's key endpoint
        self.jwks = jwks or jwt.PyJWKClient(url, cache_keys=True)

    def __call__(self, token: str) -> User:
        key = self.jwks.get_signing_key_from_jwt(token)      # the provider's public key, picked by "kid"
        claims = jwt.decode(
            token, key.key,
            algorithms=["RS256"],                             # never "none", never a shared secret
            audience=self.audience,                           # issued for this API
            issuer=self.issuer,                               # by our provider
            options={"require": ["exp", "iss", "aud", "sub"]},
        )
        return User(sub=claims["sub"], name=claims.get("preferred_username", claims["sub"]))
