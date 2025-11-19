<script>
    import { fastapi } from "../lib/api.js"
    import Error from "../components/Error.svelte"
    import { link, push } from 'svelte-spa-router'
    import moment  from 'moment'
    import { is_login, username } from "../lib/store"
    import { marked }   from 'marked'
    moment.locale('ko')
    export let params = {}
    let question_id = params.question_id
    let question = {answers:[], voter: [], content: ''}
    let content = ""
    let error = {detail:[]}

    function get_question() {
        fastapi("get", "/api/question/detail/" + question_id, {}, (json) => {
            question = json
        })
    }

    get_question()

    function post_answer(event) {
        event.preventDefault()
        let url = "/api/answer/create/" + question_id
        let params = {
            content: content
        }
        fastapi('post', url, params, 
            (json) => {
                content = ''
                error = {detail:[]}
                get_question()
            },
            (err_json) => {
                error = err_json
            }
        )
    }

    function delete_question(_question_id){
        if(window.confirm('정말로 삭제하시겠습니까?')) {
            let url = "/api/question/delete/" + _question_id
            fastapi('delete',url,{},
                (json) => {
                    push('/')
                },
                (err_json) => {
                    error = err_json
                }
            )
        }
    }

    function delete_answer(_answer_id){
        if(window.confirm('정말로 삭제하시겠습니까?')) {
            let url = "/api/answer/delete/"
            let params = {
                answer_id: _answer_id
            }
            fastapi('delete',url,params,
                (json) => {
                    get_question()
                },
                (err_json) => {
                    error = err_json
                }
            )
        }
    }

    function vote_question(_question_id){
        if(window.confirm('정 말 로 추 천 하 시 겠 습 니 까 ? '))  {
        let url = "/api/question/vote/" 
        let params = {
            question_id: _question_id
        }
        fastapi('post',url, params,
            (json) => {
                get_question()
            },
            (err_json) => {
                error = err_json
                }
            )
        }
    }

    function vote_answer(_answer_id){
        if(window.confirm('정 말 로 추 천 하 시 겠 습 니 까 ? '))  {
        let url = "/api/answer/vote/" 
        let params = {
            answer_id: _answer_id
        }
        fastapi('post',url, params,
            (json) => {
                get_question()
            },
            (err_json) => {
                error = err_json
                }
            )
        }
    }
</script>

<div class="container my-3">
    <!-- 질문 -->
    <h2 class="border-bottom py-2">{question.subject}</h2>
    <div class="card my-3">
        <div class="card-body">
            {#if question.content}
                {@html marked.parse(question.content)}
            {/if}
            <div class="d-flex justify-content-end">
                {#if question.modify_date}
                <div class="badge bg-light text-dark p-2 text-start">
                    <div class ="mb-2">modified at</div>
                    <div>{moment(question.modify_date).format("YYYY년 MM월 DD일 hh:mm")}</div>
                </div>
                {/if}
            </div>    
            <div class="my-3">
                <button class="btn btn-sm btn-outline-secondary"
                    on:click="{vote_question(question.id)}">
                    추 천
                    <span class ="badge rounded-pill bg-success">{question.voter.length}</span> 
                </button>
                {#if question.user && $username === question.user.username }
                <a use:link href="/question-modify/{question.id}"
                    class="btn btn-sm btn-outline-secondary">수정</a>
                <button class="btn btn-sm btn-outline-secondary"
                    on:click={() => delete_question(question.id)}>삭제</button>
                {/if}
            </div>
        </div>
    </div>

    <button class ="btn btn-secondary" on:click="{() => {push('/')}}">목록으로</button>

    <!-- 답변 목록 -->
    <h5 class="border-bottom my-3 py-2">{question.answers.length}개의 답변이 있습니다.</h5>
    {#each question.answers as answer}
    <div class="card my-3">
        <div class="card-body">
            {#if answer.content}
                {@html marked.parse(answer.content)}
            {/if}
            <div class="d-flex justify-content-end">
                {#if answer.modify_date }
                <div class="badge bg-light text-dark p-2 text-start mx-3">
                    <div class ="mb-2">modified at</div>
                    <div>{moment(answer.modify_date).format("YYYY년 MM월 DD일 hh:mm")}</div>
                </div>
                {/if}
      1      </div>
            <div class="my-3">
                <button class="btn btn-sm btn-outline-secondary"
                    on:click="{vote_answer(answer.id)}">
                    추 천
                    <span class ="badge rounded-pill bg-success">{answer.voter.length}</span> 
                </button>
                {#if answer.user && $username === answer.user.username }
                <a use:link href="/answer-modify/{answer.id}"
                    class="btn btn-sm btn-outline-secondary">수정</a>
                <button class="btn btn-sm btn-outline-secondary"
                    on:click={() => delete_answer(answer.id)}>삭제</button>
                {/if}
            </div>
        </div>
    </div>
    {/each}
    <!-- 답변 등록 -->
    <Error error={error} />
    <form method="post" class="my-3">
        <div class="mb-3">
            <textarea rows="10" bind:value={content} class="form-control" disabled={!$is_login}></textarea>
        </div>
        <input type="submit" value="답변등록" class="btn btn-primary" on:click="{post_answer}" disabled={!$is_login} />
    </form>
</div>