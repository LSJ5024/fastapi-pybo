import qs from "qs"
import { get } from "svelte/store"
import { access_token, username, is_login } from "./store"
import {push} from 'svelte-spa-router' 

const fastapi = async (operation, url, params, success_callback, failure_callback) => {
    let method = operation;
    let content_type = 'application/json';
    let body = JSON.stringify(params);

    if(operation === 'login'){
        method = 'post'
        content_type = 'application/x-www-form-urlencoded'
        body = qs.stringify(params)
    }

    let _url = import.meta.env.VITE_SERVER_URL + url;
    if (method.toLowerCase() === 'get') {
        _url += "?" + new URLSearchParams(params);
    }

    const options = {
        method: method,
        headers: {
            "Content-Type": content_type
        }
    };

    if (method.toLowerCase() !== 'get' && method.toLowerCase() !== 'delete') {
        options.body = body;
    }

    // access_token이 존재하면 Authorization 헤더 추가
    const token = get(access_token);
    if (token) {
        options.headers["Authorization"] = "Bearer " + token;
    }

    try {
        const response = await fetch(_url, options);
        console.log(response); // 응답 객체 확인

        if (response.status === 204) { // No Content
            if (success_callback) {
                success_callback();
            }
            return;
        }

        const json = await response.json();

        if (response.ok) { // status가 200-299 사이일 때 true
            if (success_callback) {
                success_callback(json);
            }
        } else { // !response.ok 일 때
            if (failure_callback) {
                failure_callback(json);
            } else {
                alert(JSON.stringify(json));
            }
        }
    } catch (error) {
        console.error("API call failed:", error);
        alert("An error occurred: " + error.message);
    }
};

export { fastapi };