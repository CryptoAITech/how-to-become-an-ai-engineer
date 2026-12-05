// Sign-in with the OIDC provider (Keycloak in the demo). Authorization Code flow with PKCE:
// the browser never sees a client secret, and the API only ever gets a short-lived access token.
import { UserManager, WebStorageStateStore } from "oidc-client-ts";

export const auth = new UserManager({
  authority: import.meta.env.VITE_OIDC_ISSUER,
  client_id: import.meta.env.VITE_OIDC_CLIENT_ID,
  redirect_uri: `${window.location.origin}/callback`,
  post_logout_redirect_uri: `${window.location.origin}/`,
  response_type: "code",
  scope: "openid profile email",
  userStore: new WebStorageStateStore({ store: window.sessionStorage }),
});
